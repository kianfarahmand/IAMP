"""Small, solver-agnostic mesh-convergence reporting utilities."""
from __future__ import annotations
import numpy as np


def convergence_report(resolutions, values, tolerance=0.02):
    """Compare a scalar result across ordered mesh resolutions.

    ``resolutions`` may be element counts or characteristic spacings; it is
    recorded but not interpreted. Relative changes use the previous result as
    denominator. A final pair within tolerance is labelled converged; this is a
    numerical screening criterion, not proof of discretisation accuracy.
    """
    r = np.asarray(resolutions, dtype=float); v = np.asarray(values, dtype=float)
    if r.ndim != 1 or v.ndim != 1 or len(r) != len(v) or len(r) < 2:
        raise ValueError("resolutions and values must be 1-D arrays of equal length >= 2")
    if not np.isfinite(r).all() or not np.isfinite(v).all() or np.any(r <= 0):
        raise ValueError("inputs must be finite and resolutions positive")
    if np.any(np.diff(r) <= 0):
        raise ValueError("resolutions must be strictly increasing")
    if tolerance < 0 or not np.isfinite(tolerance):
        raise ValueError("tolerance must be finite and non-negative")
    denom = np.maximum(np.abs(v[:-1]), np.finfo(float).eps)
    changes = np.abs(np.diff(v))/denom
    return {"resolutions": r, "values": v, "relative_changes": changes,
            "tolerance": float(tolerance),
            "converged": bool(changes[-1] <= tolerance)}
