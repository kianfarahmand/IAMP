"""Voxel-conforming tetrahedralisation of implicit TPMS material regions.

This is a robust structured-grid volume mesher, not an exact smooth-boundary
conformal mesher. Its boundary conforms to the sampled voxel geometry.
"""
from __future__ import annotations
import numpy as np
from iamp.geometry.tpms import tpms_field, tpms_solid, tpms_sheet
from .tetra import voxel_to_tetra, TetraMesh


def tpms_to_tetra(kind="gyroid", shape=(32, 32, 32),
                  bounds=((0.0, 2*np.pi),)*3, level=0.0,
                  solid_side="greater", representation="solid", thickness=0.15,
                  period=2*np.pi) -> TetraMesh:
    """Create a tetrahedral RVE by sampling a TPMS field at voxel centres.

    ``shape`` is the number of voxels per axis. The resulting mesh spans the
    requested bounds. ``representation`` is ``solid`` or ``sheet``. The
    boundary follows the voxelised material mask, so resolution studies are
    required before quantitative use.
    """
    if len(shape) != 3 or any(int(n) != n or n < 1 for n in shape):
        raise ValueError("shape must contain three positive integer voxel counts")
    if len(bounds) != 3 or any(len(pair) != 2 or pair[1] <= pair[0] for pair in bounds):
        raise ValueError("bounds must contain three increasing (min, max) pairs")
    shape = tuple(int(n) for n in shape)
    spacing = tuple((float(b)-float(a))/n for n, (a,b) in zip(shape, bounds))
    centre_bounds = tuple((float(a)+d/2, float(b)-d/2)
                          for (a,b),d in zip(bounds, spacing))
    _, _, _, phi = tpms_field(kind, shape=shape, bounds=centre_bounds, period=period)
    if representation == "solid":
        mask = tpms_solid(phi, level=level, solid_side=solid_side)
    elif representation == "sheet":
        mask = tpms_sheet(phi, thickness=thickness, level=level)
    else:
        raise ValueError("representation must be 'solid' or 'sheet'")
    return voxel_to_tetra(mask, spacing=spacing, origin=tuple(float(p[0]) for p in bounds))
