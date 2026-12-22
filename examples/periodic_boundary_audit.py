"""Audit periodic node correspondence for a generated TPMS tetrahedral RVE."""
import numpy as np
from iamp import tpms_to_tetra
from iamp.meshing.periodic import periodic_pair_report, write_periodic_pairs

mesh = tpms_to_tetra("gyroid", shape=(20,20,20), representation="sheet", thickness=0.2)
print(periodic_pair_report(mesh.nodes, atol=1e-8))
write_periodic_pairs(mesh.nodes, "gyroid_periodic_pairs.csv", atol=1e-8)
