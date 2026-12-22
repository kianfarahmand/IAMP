"""Voxel-to-linear-tetrahedral conversion and mesh integrity utilities."""
from __future__ import annotations
from dataclasses import dataclass
from itertools import product
import numpy as np


@dataclass
class TetraMesh:
    nodes: np.ndarray       # (N,3), Cartesian coordinates
    elements: np.ndarray    # (M,4), zero-based node indices
    voxel_shape: tuple
    spacing: tuple

    def validate(self):
        if self.nodes.ndim != 2 or self.nodes.shape[1] != 3:
            raise ValueError("nodes must have shape (N,3)")
        if self.elements.ndim != 2 or self.elements.shape[1] != 4:
            raise ValueError("elements must have shape (M,4)")
        if len(self.elements) and (self.elements.min() < 0 or self.elements.max() >= len(self.nodes)):
            raise ValueError("element connectivity references an invalid node")
        if len(self.elements) and np.any(np.diff(np.sort(self.elements, axis=1), axis=1) == 0):
            raise ValueError("tetrahedron contains repeated node indices")
        return True


def voxel_to_tetra(voxels, spacing=(1.0, 1.0, 1.0), origin=(0.0, 0.0, 0.0)):
    """Convert each occupied voxel to six conforming C3D4 tetrahedra.

    Shared grid vertices are deduplicated globally. The fixed body-diagonal
    subdivision is conforming across adjacent occupied voxels. Boundary shape
    follows the voxel mask and is therefore stair-stepped.
    """
    mask = np.asarray(voxels, dtype=bool)
    if mask.ndim != 3 or any(n < 1 for n in mask.shape):
        raise ValueError("voxels must be a non-empty 3-D array")
    spacing = tuple(map(float, spacing)); origin = tuple(map(float, origin))
    if len(spacing) != 3 or len(origin) != 3 or any(v <= 0 for v in spacing):
        raise ValueError("spacing must be three positive values and origin three values")
    # Local cube corner order: 000,100,010,110,001,101,011,111.
    offsets = [(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1),(0,1,1),(1,1,1)]
    pattern = [(0,1,3,7),(0,3,2,7),(0,2,6,7),(0,6,4,7),(0,4,5,7),(0,5,1,7)]
    node_map, nodes, elements = {}, [], []
    for i, j, k in np.argwhere(mask):
        ids = []
        for di, dj, dk in offsets:
            key = (int(i+di), int(j+dj), int(k+dk))
            if key not in node_map:
                node_map[key] = len(nodes)
                nodes.append(tuple(origin[a] + key[a]*spacing[a] for a in range(3)))
            ids.append(node_map[key])
        elements.extend(tuple(ids[q] for q in tet) for tet in pattern)
    mesh = TetraMesh(np.asarray(nodes, dtype=float).reshape((-1,3)),
                     np.asarray(elements, dtype=np.int64).reshape((-1,4)),
                     tuple(mask.shape), spacing)
    mesh.validate()
    return mesh


def tetra_quality(mesh: TetraMesh):
    """Compute tetra volumes, edge-ratio quality and degeneracy flags.

    quality is 0..1, with 1 for a regular tetrahedron. It is a scale-free
    edge-length metric, not a substitute for solver-specific quality checks.
    """
    p = mesh.nodes[mesh.elements]
    mat = p[:, 1:, :] - p[:, :1, :]
    volumes = np.abs(np.linalg.det(mat)) / 6.0
    edges = np.stack([np.linalg.norm(p[:,a]-p[:,b], axis=1)
                      for a,b in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))], axis=1)
    max_e = edges.max(axis=1)
    min_e = edges.min(axis=1)
    quality = np.divide(min_e, max_e, out=np.zeros_like(min_e), where=max_e > 0)
    return {"volume": volumes, "edge_ratio_quality": quality,
            "degenerate": volumes <= np.finfo(float).eps,
            "min_volume": float(volumes.min()) if len(volumes) else 0.0,
            "min_quality": float(quality.min()) if len(quality) else 0.0,
            "mean_quality": float(quality.mean()) if len(quality) else 0.0}


def periodic_face_nodes(mesh: TetraMesh, axis=0, atol=1e-9):
    """Return paired node indices on opposite faces, sorted by transverse coords.

    Only nodes with matching transverse coordinates are paired. This reports
    correspondence; it does not impose periodic displacement equations.
    """
    if axis not in (0,1,2):
        raise ValueError("axis must be 0, 1, or 2")
    xyz = mesh.nodes
    lo, hi = xyz[:,axis].min(), xyz[:,axis].max()
    left = np.flatnonzero(np.isclose(xyz[:,axis], lo, atol=atol))
    right = np.flatnonzero(np.isclose(xyz[:,axis], hi, atol=atol))
    other = [a for a in range(3) if a != axis]
    def key(idx): return tuple(np.round(xyz[idx, other] / max(atol,1e-12)).astype(np.int64))
    lookup = {key(i): int(i) for i in right}
    pairs = [(int(i), lookup[key(i)]) for i in left if key(i) in lookup]
    return np.asarray(pairs, dtype=np.int64).reshape((-1,2))


def refine_voxels(voxels, factor=2):
    """Nearest-neighbour isotropic voxel refinement by an integer factor."""
    mask = np.asarray(voxels, dtype=bool)
    if mask.ndim != 3 or int(factor) != factor or factor < 1:
        raise ValueError("voxels must be 3-D and factor a positive integer")
    return np.repeat(np.repeat(np.repeat(mask, int(factor), 0), int(factor), 1), int(factor), 2)
