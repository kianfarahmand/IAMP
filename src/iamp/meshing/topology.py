"""Tetrahedral boundary extraction and topology diagnostics."""
from __future__ import annotations
from collections import Counter
import numpy as np
from .tetra import TetraMesh
from .surface import SurfaceMesh

_LOCAL_FACES = ((0,1,2),(0,1,3),(0,2,3),(1,2,3))


def boundary_faces(mesh: TetraMesh):
    """Return exterior triangular faces as node indices, plus face counts.

    Face orientation is inherited from local tetra connectivity and is not
    guaranteed to point outwards. Faces shared by two tetrahedra are internal.
    """
    mesh.validate()
    faces = [tuple(int(e[i]) for i in f) for e in mesh.elements for f in _LOCAL_FACES]
    counts = Counter(tuple(sorted(f)) for f in faces)
    exterior = [f for f in faces if counts[tuple(sorted(f))] == 1]
    nonmanifold = sum(v > 2 for v in counts.values())
    return np.asarray(exterior, dtype=np.int64).reshape((-1,3)), {
        "unique_faces": len(counts), "boundary_faces": len(exterior),
        "nonmanifold_faces": int(nonmanifold),
        "interior_faces": sum(v == 2 for v in counts.values())}


def tetra_boundary_surface(mesh: TetraMesh) -> SurfaceMesh:
    """Extract the exterior triangle soup using the volume mesh node array."""
    faces, _ = boundary_faces(mesh)
    used = np.unique(faces) if len(faces) else np.array([], dtype=np.int64)
    remap = np.full(len(mesh.nodes), -1, dtype=np.int64)
    remap[used] = np.arange(len(used))
    return SurfaceMesh(mesh.nodes[used].copy(), remap[faces])


def tetra_topology(mesh: TetraMesh):
    """Summarise element counts, connected components and exterior topology."""
    mesh.validate()
    n = len(mesh.elements)
    parent = np.arange(n, dtype=np.int64)
    def root(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return int(a)
    owners = {}
    for ei, elem in enumerate(mesh.elements):
        for face in _LOCAL_FACES:
            key = tuple(sorted(int(elem[i]) for i in face))
            if key in owners:
                a, b = root(ei), root(owners[key]); parent[a] = b
            else:
                owners[key] = ei
    components = len({root(i) for i in range(n)}) if n else 0
    _, face_info = boundary_faces(mesh)
    return {"nodes": len(mesh.nodes), "elements": n,
            "connected_components": components, **face_info}
