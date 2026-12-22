"""Implicit TPMS scalar fields and threshold-based material representations."""
from __future__ import annotations
import numpy as np

SUPPORTED = ("gyroid", "diamond", "primitive")


def _coordinates(shape, bounds):
    if len(shape) != 3 or any(int(n) < 2 for n in shape):
        raise ValueError("shape must contain three integers >= 2")
    if len(bounds) != 3:
        raise ValueError("bounds must contain three (min, max) pairs")
    axes = [np.linspace(float(a), float(b), int(n), endpoint=True)
            for n, (a, b) in zip(shape, bounds)]
    if any(b <= a for a, b in bounds):
        raise ValueError("each upper bound must exceed its lower bound")
    return np.meshgrid(*axes, indexing="ij")


def tpms_field(kind: str, shape=(32, 32, 32), bounds=((0, 2*np.pi),)*3,
               period=2*np.pi):
    """Return (x,y,z,phi) for a dimensionless implicit TPMS field.

    The sign convention is architecture-specific but consistent within each
    field. A period of 2*pi gives one trigonometric repeat over 2*pi units.
    """
    kind = kind.lower()
    if kind not in SUPPORTED:
        raise ValueError(f"kind must be one of {SUPPORTED}")
    if period <= 0:
        raise ValueError("period must be positive")
    x, y, z = _coordinates(shape, bounds)
    k = 2*np.pi/float(period)
    X, Y, Z = k*x, k*y, k*z
    sx, sy, sz = np.sin(X), np.sin(Y), np.sin(Z)
    cx, cy, cz = np.cos(X), np.cos(Y), np.cos(Z)
    if kind == "gyroid":
        phi = sx*cy + sy*cz + sz*cx
    elif kind == "diamond":
        phi = sx*sy*sz + sx*cy*cz + cx*sy*cz + cx*cy*sz
    else:  # primitive
        phi = cx + cy + cz
    return x, y, z, phi


def tpms_solid(phi, level=0.0, solid_side="greater"):
    """Threshold a TPMS field into a binary solid volume."""
    if solid_side not in ("greater", "less"):
        raise ValueError("solid_side must be 'greater' or 'less'")
    return np.asarray(phi) >= level if solid_side == "greater" else np.asarray(phi) <= level


def tpms_sheet(phi, thickness=0.15, level=0.0):
    """Return a sheet-like region |phi-level| <= thickness (field units)."""
    if thickness < 0:
        raise ValueError("thickness must be non-negative")
    return np.abs(np.asarray(phi) - level) <= thickness


def tpms_network(phi, level=0.0, side="greater"):
    """Return one side of the zero-level TPMS partition (network region)."""
    return tpms_solid(phi, level=level, solid_side=side)
