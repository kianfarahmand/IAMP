"""Analytical baseline: periodic homogenisation of a homogeneous cube."""
import numpy as np
from iamp.meshing.tetra import voxel_to_tetra
from iamp.homogenization import isotropic_stiffness, periodic_homogenize

mesh = voxel_to_tetra(np.ones((2, 2, 2), dtype=bool), spacing=(0.5, 0.5, 0.5))
E, nu = 1200.0, 0.28
C_eff = periodic_homogenize(mesh, young_modulus=E, poisson_ratio=nu)
C_reference = isotropic_stiffness(E, nu)
print("Effective stiffness matrix:\n", np.array2string(C_eff, precision=5))
print("Maximum absolute deviation from analytical reference:",
      float(np.max(np.abs(C_eff - C_reference))))
