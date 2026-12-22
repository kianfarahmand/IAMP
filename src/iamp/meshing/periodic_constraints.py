"""Affine-periodic displacement constraints for Abaqus-compatible FE decks.

The implementation builds periodic equivalence classes from opposite-face
node pairs, then constrains every non-representative node to one representative.
This avoids emitting redundant constraints for edge and corner nodes.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import numpy as np
from .periodic import periodic_boundary_pairs


@dataclass(frozen=True)
class AffineEquation:
    """One scalar linear equation: sum(coefficient * nodal_dof) = 0."""
    terms: tuple[tuple[int, int, float], ...]
    component: int
    node: int
    representative: int


def _strain_coefficients(delta):
    """Return 3x6 map from engineering-Voigt strain to affine displacement."""
    dx, dy, dz = map(float, delta)
    return np.array([
        [dx, 0.0, 0.0, 0.0, 0.5 * dz, 0.5 * dy],
        [0.0, dy, 0.0, 0.5 * dz, 0.0, 0.5 * dx],
        [0.0, 0.0, dz, 0.5 * dy, 0.5 * dx, 0.0],
    ], dtype=float)


def build_affine_periodic_equations(nodes, atol=1e-8, first_reference_node=None):
    """Build independent affine-periodic equations for a fully periodic RVE.

    Parameters
    ----------
    nodes : (N,3) array
        Mesh node coordinates. Abaqus node labels are assumed to be row index+1.
    atol : float
        Coordinate tolerance used to pair opposite faces.
    first_reference_node : int or None
        First of six reserved Abaqus reference-node labels. Defaults to N+1.

    Returns
    -------
    dict
        Equations, six reference-node labels, pair counts, and equivalence groups.

    Notes
    -----
    Reference-node DOF 1 controls engineering strain components in order
    [xx, yy, zz, yz, xz, xy]. The caller must prescribe these six DOFs in the
    analysis step. This function does not create load cases or solve the model.
    """
    xyz = np.asarray(nodes, dtype=float)
    pairs = periodic_boundary_pairs(xyz, atol=atol)
    n = len(xyz)
    first = n + 1 if first_reference_node is None else int(first_reference_node)
    if first <= n or first + 5 > 999999999:
        raise ValueError("reference node labels must be six valid labels above mesh labels")

    parent = np.arange(n, dtype=np.int64)
    rank = np.zeros(n, dtype=np.int8)

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = int(parent[a])
        return a

    def union(a, b):
        ra, rb = find(int(a)), find(int(b))
        if ra == rb:
            return
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1

    for axis_pairs in pairs.values():
        for a, b in axis_pairs:
            union(a, b)

    groups = {}
    for i in range(n):
        groups.setdefault(find(i), []).append(i)

    ref_nodes = tuple(range(first, first + 6))
    equations = []
    for members in groups.values():
        if len(members) < 2:
            continue
        # Pick the geometrically lowest node, independent of input row ordering.
        rep = min(members, key=lambda i: tuple(xyz[i].tolist()))
        for node in members:
            if node == rep:
                continue
            macro = _strain_coefficients(xyz[node] - xyz[rep])
            for dof in range(3):
                terms = [(node + 1, dof + 1, 1.0),
                         (rep + 1, dof + 1, -1.0)]
                for k, coefficient in enumerate(macro[dof]):
                    if abs(coefficient) > 0.0:
                        terms.append((ref_nodes[k], 1, -float(coefficient)))
                equations.append(AffineEquation(tuple(terms), dof + 1,
                                                node + 1, rep + 1))

    return {
        "equations": tuple(equations),
        "reference_nodes": ref_nodes,
        "pair_counts": {"x": len(pairs[0]), "y": len(pairs[1]), "z": len(pairs[2])},
        "equivalence_groups": tuple(tuple(i + 1 for i in sorted(g))
                                     for g in groups.values() if len(g) > 1),
        "voigt_order": ("xx", "yy", "zz", "yz", "xz", "xy"),
        "node_count": n,
    }


def write_abaqus_periodic_equations(nodes, path, atol=1e-8,
                                    first_reference_node=None,
                                    reference_offset=None):
    """Write reference nodes and *EQUATION constraints to an Abaqus include.

    The six reference-node DOF-1 values are macro engineering strains. Apply
    unit values one at a time for six stiffness columns, or prescribed strain
    combinations for a general loading state. Reference nodes are placed away
    from the RVE; their coordinates are bookkeeping only.
    """
    xyz = np.asarray(nodes, dtype=float)
    data = build_affine_periodic_equations(
        xyz, atol=atol, first_reference_node=first_reference_node)
    refs = data["reference_nodes"]
    if reference_offset is None:
        span = float(np.max(xyz.max(axis=0) - xyz.min(axis=0)))
        reference_offset = max(span, 1.0) * 2.0
    offset = float(reference_offset)
    if not np.isfinite(offset) or offset <= 0:
        raise ValueError("reference_offset must be finite and positive")
    anchor = xyz.max(axis=0) + offset
    path = Path(path)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("** IAMP affine-periodic constraints; engineering Voigt: xx,yy,zz,yz,xz,xy\n")
        f.write("** Prescribe macro strain components on reference-node DOF 1.\n")
        f.write("*NODE\n")
        for k, label in enumerate(refs):
            p = anchor + np.array([k * offset, 0.0, 0.0])
            f.write(f"{label}, {p[0]:.12g}, {p[1]:.12g}, {p[2]:.12g}\n")
        for eq in data["equations"]:
            f.write("*EQUATION\n")
            f.write(f"{len(eq.terms)}\n")
            for start in range(0, len(eq.terms), 4):
                chunk = eq.terms[start:start + 4]
                f.write(", ".join(f"{node}, {dof}, {coef:.16g}"
                                   for node, dof, coef in chunk) + "\n")
    return {**data, "path": path, "reference_offset": offset}
