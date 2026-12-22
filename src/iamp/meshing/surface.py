"""Optional marching-cubes extraction and diagnostics for implicit surfaces.

This module creates triangle surface meshes only; it does not create a
conformal tetrahedral volume mesh.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import numpy as np

@dataclass
class SurfaceMesh:
    vertices: np.ndarray
    faces: np.ndarray
    normals: Optional[np.ndarray] = None

    def __post_init__(self):
        self.vertices = np.asarray(self.vertices, dtype=float)
        self.faces = np.asarray(self.faces, dtype=np.int64)
        if self.vertices.ndim != 2 or self.vertices.shape[1] != 3:
            raise ValueError("vertices must have shape (n, 3)")
        if self.faces.ndim != 2 or self.faces.shape[1] != 3:
            raise ValueError("faces must have shape (m, 3)")
        if self.faces.size and (self.faces.min() < 0 or self.faces.max() >= len(self.vertices)):
            raise ValueError("face indices are outside the vertex array")
        if not np.isfinite(self.vertices).all():
            raise ValueError("vertices must be finite")


def extract_isosurface(field, level=0.0, spacing=(1.0, 1.0, 1.0), origin=(0, 0, 0),
                       step_size=1, allow_degenerate=False) -> SurfaceMesh:
    """Extract a triangle isosurface with scikit-image marching cubes.

    ``field`` axes are interpreted in x,y,z order. ``spacing`` is the physical
    sample spacing on each axis and ``origin`` is the coordinate of index 0.
    The surface is clipped to the sampled box; it may be open at box boundaries.
    """
    a = np.asarray(field, dtype=float)
    if a.ndim != 3 or min(a.shape) < 2 or not np.isfinite(a).all():
        raise ValueError("field must be a finite 3-D array with each dimension >= 2")
    sp = np.asarray(spacing, dtype=float); org = np.asarray(origin, dtype=float)
    if sp.shape != (3,) or np.any(sp <= 0) or not np.isfinite(sp).all():
        raise ValueError("spacing must contain three finite positive values")
    if org.shape != (3,) or not np.isfinite(org).all():
        raise ValueError("origin must contain three finite values")
    if not np.isfinite(level) or not (a.min() <= level <= a.max()):
        raise ValueError("level must lie within the field range")
    if int(step_size) != step_size or step_size < 1:
        raise ValueError("step_size must be a positive integer")
    try:
        from skimage.measure import marching_cubes
    except ImportError as exc:
        raise ImportError("extract_isosurface requires scikit-image; install iamp[geometry]") from exc
    verts, faces, normals, _ = marching_cubes(a, level=float(level), spacing=tuple(sp),
        step_size=int(step_size), allow_degenerate=bool(allow_degenerate))
    return SurfaceMesh(verts + org, faces, normals)


def surface_quality(mesh: SurfaceMesh) -> dict:
    """Return triangle area/shape and edge-incidence diagnostics."""
    v, f = mesh.vertices, mesh.faces
    if not len(f):
        return {"area": np.array([]), "degenerate": np.array([], dtype=bool),
                "edge_ratio_quality": np.array([]), "total_area": 0.0,
                "boundary_edges": 0, "nonmanifold_edges": 0,
                "watertight": False, "signed_volume": 0.0}
    tri = v[f]
    e0 = np.linalg.norm(tri[:,1]-tri[:,0], axis=1)
    e1 = np.linalg.norm(tri[:,2]-tri[:,1], axis=1)
    e2 = np.linalg.norm(tri[:,0]-tri[:,2], axis=1)
    cross = np.cross(tri[:,1]-tri[:,0], tri[:,2]-tri[:,0])
    area = 0.5*np.linalg.norm(cross, axis=1)
    maxe = np.maximum.reduce([e0,e1,e2]); mine = np.minimum.reduce([e0,e1,e2])
    deg = area <= np.finfo(float).eps * np.maximum(maxe**2, 1.0)
    ratio = np.divide(mine, maxe, out=np.zeros_like(mine), where=maxe > 0)
    edges = np.sort(np.vstack((f[:,[0,1]], f[:,[1,2]], f[:,[2,0]])), axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)
    boundary = int(np.count_nonzero(counts == 1)); nonmanifold = int(np.count_nonzero(counts > 2))
    # Signed volume is meaningful as enclosed volume only for a closed, consistently oriented surface.
    signed_volume = float(np.einsum('ij,ij->i', tri[:,0], np.cross(tri[:,1],tri[:,2])).sum()/6.0)
    return {"area": area, "degenerate": deg, "edge_ratio_quality": ratio,
            "total_area": float(area.sum()), "boundary_edges": boundary,
            "nonmanifold_edges": nonmanifold,
            "watertight": bool(boundary == 0 and nonmanifold == 0),
            "signed_volume": signed_volume}


def write_obj(mesh: SurfaceMesh, path) -> Path:
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('w', encoding='utf-8') as out:
        out.write('# IAMP triangle surface mesh\n')
        for x,y,z in mesh.vertices: out.write(f'v {x:.12g} {y:.12g} {z:.12g}\n')
        for a,b,c in mesh.faces: out.write(f'f {a+1} {b+1} {c+1}\n')
    return p


def write_stl(mesh: SurfaceMesh, path, solid_name='iamp_surface') -> Path:
    """Write an ASCII STL. STL does not preserve shared vertex identities."""
    p = Path(path); p.parent.mkdir(parents=True, exist_ok=True)
    tri = mesh.vertices[mesh.faces]
    with p.open('w', encoding='ascii') as out:
        out.write(f'solid {solid_name}\n')
        for t in tri:
            n = np.cross(t[1]-t[0], t[2]-t[0]); norm = np.linalg.norm(n)
            n = n/norm if norm else np.zeros(3)
            out.write(' facet normal '+' '.join(f'{x:.9g}' for x in n)+'\n  outer loop\n')
            for point in t: out.write('   vertex '+' '.join(f'{x:.9g}' for x in point)+'\n')
            out.write('  endloop\n endfacet\n')
        out.write(f'endsolid {solid_name}\n')
    return p
