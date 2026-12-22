"""Small-strain periodic homogenisation for fully periodic linear tetrahedral RVEs.

The implementation uses linear C3D4 elements, isotropic constituent elasticity,
engineering-Voigt strain ordering [xx, yy, zz, yz, xz, xy], and periodic
fluctuation constraints obtained by identifying opposite-boundary nodes.
It is intended as a transparent research baseline, not a production solver.
"""
from __future__ import annotations
import numpy as np

VOIGT_ORDER = ("xx", "yy", "zz", "yz", "xz", "xy")


def isotropic_stiffness(young_modulus: float, poisson_ratio: float) -> np.ndarray:
    """Return the 6x6 isotropic stiffness matrix in engineering-Voigt form."""
    E, nu = float(young_modulus), float(poisson_ratio)
    if E <= 0 or not (-1.0 < nu < 0.5):
        raise ValueError("require E > 0 and -1 < nu < 0.5")
    lam = E * nu / ((1 + nu) * (1 - 2 * nu))
    mu = E / (2 * (1 + nu))
    D = np.zeros((6, 6), dtype=float)
    D[:3, :3] = lam
    np.fill_diagonal(D[:3, :3], lam + 2 * mu)
    D[3:, 3:] = np.eye(3) * mu
    return D


def _strain_displacement(x: np.ndarray):
    J = np.column_stack((x[1] - x[0], x[2] - x[0], x[3] - x[0]))
    detJ = float(np.linalg.det(J))
    if abs(detJ) <= 1e-14:
        raise ValueError("degenerate tetrahedron encountered")
    invJ = np.linalg.inv(J)
    grads = np.vstack((-invJ.sum(axis=0), invJ))
    B = np.zeros((6, 12), dtype=float)
    for a, (gx, gy, gz) in enumerate(grads):
        c = 3 * a
        B[0, c] = gx; B[1, c + 1] = gy; B[2, c + 2] = gz
        B[3, c + 1] = gz; B[3, c + 2] = gy
        B[4, c] = gz; B[4, c + 2] = gx
        B[5, c] = gy; B[5, c + 1] = gx
    return B, abs(detJ) / 6.0


def _macro_strain_tensor(column: int) -> np.ndarray:
    e = np.zeros((3, 3), dtype=float)
    if column < 3:
        e[column, column] = 1.0
    else:
        i, j = ((1, 2), (0, 2), (0, 1))[column - 3]
        e[i, j] = e[j, i] = 0.5
    return e


def _periodic_node_classes(nodes: np.ndarray, atol: float):
    lo, hi = nodes.min(axis=0), nodes.max(axis=0)
    lengths = hi - lo
    if np.any(lengths <= atol):
        raise ValueError("RVE must have positive extent in all three directions")
    # Verify each pair of opposite faces has the same transverse node pattern.
    for axis in range(3):
        other = [a for a in range(3) if a != axis]
        low = nodes[np.isclose(nodes[:, axis], lo[axis], atol=atol)][:, other]
        high = nodes[np.isclose(nodes[:, axis], hi[axis], atol=atol)][:, other]
        key = lambda a: sorted(tuple(np.round((p - lo[other]) / atol).astype(np.int64)) for p in a)
        if key(low) != key(high):
            raise ValueError(f"opposite faces on axis {axis} do not have matching nodes")
    scaled = (nodes - lo) / lengths
    wrapped = np.mod(scaled, 1.0)
    wrapped[np.isclose(wrapped, 1.0, atol=atol / max(lengths))] = 0.0
    quant = np.round(wrapped / (atol / max(lengths))).astype(np.int64)
    _, classes = np.unique(quant, axis=0, return_inverse=True)
    return classes, lo, hi


def periodic_homogenize(mesh, young_modulus=200000.0, poisson_ratio=0.3,
                        atol=1e-9, return_details=False):
    """Compute effective 6x6 stiffness for a fully periodic tetrahedral RVE.

    Requires SciPy. Opposite-face nodes are tied through periodic fluctuation
    equivalence; affine displacement is applied from the macroscopic strain.
    A single periodic master node is fixed to remove rigid translation.
    The mesh must represent a connected, fully periodic solid phase with
    matching opposite-face node patterns. Void regions are represented by the
    absence of elements; disconnected or mechanism-dominated RVEs may be singular.
    """
    try:
        from scipy.sparse import coo_matrix
        from scipy.sparse.linalg import spsolve
    except ImportError as exc:
        raise ImportError("periodic_homogenize requires SciPy; install iamp[solver]") from exc
    mesh.validate()
    if len(mesh.nodes) == 0 or len(mesh.elements) == 0:
        raise ValueError("mesh must contain nodes and tetrahedral elements")
    if atol <= 0:
        raise ValueError("atol must be positive")
    D = isotropic_stiffness(young_modulus, poisson_ratio)
    classes, lo, hi = _periodic_node_classes(mesh.nodes, atol)
    nmaster = int(classes.max()) + 1
    if nmaster < 1:
        raise ValueError("no periodic master nodes found")
    ndof = 3 * nmaster
    Krows, Kcols, Kdata = [], [], []
    elem_data = []
    total_volume = 0.0
    for conn in mesh.elements:
        x = mesh.nodes[conn]
        B, vol = _strain_displacement(x)
        Ke = vol * (B.T @ D @ B)
        dofs = np.array([3 * classes[n] + d for n in conn for d in range(3)], dtype=int)
        rr, cc = np.meshgrid(dofs, dofs, indexing="ij")
        Krows.extend(rr.ravel()); Kcols.extend(cc.ravel()); Kdata.extend(Ke.ravel())
        elem_data.append((conn, B, vol, Ke))
        total_volume += vol
    K = coo_matrix((Kdata, (Krows, Kcols)), shape=(ndof, ndof)).tocsr()
    # Pin one periodic master node to eliminate the three rigid translations.
    fixed = np.array([0, 1, 2], dtype=int)
    free = np.setdiff1d(np.arange(ndof), fixed)
    Ceff = np.zeros((6, 6), dtype=float)
    fluctuations = []
    for load in range(6):
        eps = _macro_strain_tensor(load)
        rhs = np.zeros(ndof, dtype=float)
        affine_local = []
        for conn, B, vol, Ke in elem_data:
            u_aff = (mesh.nodes[conn] @ eps.T).reshape(12)
            dofs = np.array([3 * classes[n] + d for n in conn for d in range(3)], dtype=int)
            np.add.at(rhs, dofs, -(Ke @ u_aff))
            affine_local.append((conn, B, vol, u_aff, dofs))
        q = np.zeros(ndof, dtype=float)
        try:
            q[free] = spsolve(K[free][:, free], rhs[free])
        except Exception as exc:
            raise RuntimeError("periodic RVE stiffness solve failed; check connectivity and mechanisms") from exc
        if not np.all(np.isfinite(q)):
            raise RuntimeError("periodic RVE is singular or ill-conditioned")
        avg_stress = np.zeros(6, dtype=float)
        for conn, B, vol, u_aff, dofs in affine_local:
            qloc = np.array([q[3 * classes[n] + d] for n in conn for d in range(3)])
            strain = B @ (u_aff + qloc)
            avg_stress += vol * (D @ strain)
        Ceff[:, load] = avg_stress / total_volume
        fluctuations.append(q)
    Ceff = 0.5 * (Ceff + Ceff.T)
    if return_details:
        return {"effective_stiffness": Ceff, "volume_fraction": total_volume / np.prod(hi - lo),
                "rve_volume": float(np.prod(hi - lo)), "solid_volume": total_volume,
                "voigt_order": VOIGT_ORDER, "periodic_master_nodes": nmaster,
                "fluctuation_solutions": fluctuations}
    return Ceff
