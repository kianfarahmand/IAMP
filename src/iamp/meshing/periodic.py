"""Periodic-boundary topology auditing and node-pair export utilities."""
from __future__ import annotations
import csv
from pathlib import Path
import numpy as np


def periodic_boundary_pairs(nodes, atol=1e-8):
    """Pair nodes on opposite RVE faces for all three axes.

    Pairing is based on matching transverse coordinates. Returns a dictionary
    keyed by axis (0, 1, 2), each value an (N,2) int array [low, high]. The
    function validates complete one-to-one matching on each pair of faces.
    """
    xyz = np.asarray(nodes, dtype=float)
    if xyz.ndim != 2 or xyz.shape[1] != 3 or len(xyz) == 0:
        raise ValueError("nodes must be a non-empty (N,3) array")
    if not np.all(np.isfinite(xyz)) or atol <= 0:
        raise ValueError("coordinates must be finite and atol positive")
    lo, hi = xyz.min(axis=0), xyz.max(axis=0)
    lengths = hi - lo
    if np.any(lengths <= atol):
        raise ValueError("RVE must have positive extent along all axes")
    result = {}
    for axis in range(3):
        other = [j for j in range(3) if j != axis]
        low_ids = np.flatnonzero(np.isclose(xyz[:, axis], lo[axis], atol=atol, rtol=0))
        high_ids = np.flatnonzero(np.isclose(xyz[:, axis], hi[axis], atol=atol, rtol=0))
        def key(i):
            return tuple(np.rint((xyz[i, other] - lo[other]) / atol).astype(np.int64))
        lookup = {}
        for i in high_ids:
            k = key(i)
            if k in lookup:
                raise ValueError(f"duplicate transverse node coordinates on high face, axis {axis}")
            lookup[k] = int(i)
        pairs = []
        used = set()
        for i in low_ids:
            k = key(i)
            if k not in lookup:
                raise ValueError(f"opposite boundary node pattern mismatch on axis {axis}")
            j = lookup[k]
            if j in used:
                raise ValueError(f"non-unique periodic pairing on axis {axis}")
            used.add(j)
            pairs.append((int(i), j))
        if len(used) != len(high_ids):
            raise ValueError(f"unmatched nodes on high boundary face, axis {axis}")
        result[axis] = np.asarray(pairs, dtype=np.int64).reshape((-1, 2))
    return result


def periodic_pair_report(nodes, atol=1e-8):
    """Return concise counts and RVE bounds after successful pairing."""
    pairs = periodic_boundary_pairs(nodes, atol=atol)
    xyz = np.asarray(nodes, dtype=float)
    return {"bounds_min": xyz.min(axis=0).tolist(),
            "bounds_max": xyz.max(axis=0).tolist(),
            "pair_counts": {"x": len(pairs[0]), "y": len(pairs[1]), "z": len(pairs[2])},
            "total_face_pairs": sum(len(v) for v in pairs.values()),
            "status": "matched"}


def write_periodic_pairs(nodes, path, atol=1e-8):
    """Write axis-tagged periodic node pairs as CSV (zero-based node IDs)."""
    pairs = periodic_boundary_pairs(nodes, atol=atol)
    path = Path(path)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["axis", "low_node", "high_node"])
        for axis in range(3):
            for low, high in pairs[axis]:
                writer.writerow(["xyz"[axis], int(low), int(high)])
    return path
