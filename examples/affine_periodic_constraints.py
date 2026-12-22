"""Create an Abaqus include containing affine-periodic RVE constraints."""
import numpy as np
from iamp import tpms_to_tetra, write_abaqus_periodic_equations

# A periodic voxel-derived RVE. Its boundary is still stair-stepped.
mesh = tpms_to_tetra("gyroid", shape=(16, 16, 16),
                     representation="sheet", thickness=0.2)
report = write_abaqus_periodic_equations(
    mesh.nodes, "gyroid_affine_periodic.inc", atol=1e-8)
print("Equation count:", len(report["equations"]))
print("Macro-strain reference nodes:", report["reference_nodes"])
print("Pair counts:", report["pair_counts"])

# In the Abaqus model, include the generated file with *INCLUDE and prescribe
# DOF 1 of the six reference nodes to the desired engineering strain values.
# For a full effective stiffness matrix, execute six independent unit-strain
# cases and volume-average the resulting stresses. This script does not run FE.
