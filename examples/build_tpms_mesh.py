"""Generate a Gyroid voxel solid, tetrahedral mesh and CalculiX input deck."""
import numpy as np
from iamp.geometry.tpms import tpms_field, tpms_solid
from iamp.meshing.tetra import voxel_to_tetra, tetra_quality, periodic_face_nodes
from iamp.meshing.calculix import write_calculix

x, y, z, phi = tpms_field('gyroid', shape=(24,24,24),
                          bounds=((0,2*np.pi),)*3)
voxels = tpms_solid(phi, level=0.15, solid_side='greater')
mesh = voxel_to_tetra(voxels, spacing=(1/23,1/23,1/23))
quality = tetra_quality(mesh)
print(f"nodes={len(mesh.nodes)}, tetrahedra={len(mesh.elements)}")
print(f"minimum volume={quality['min_volume']:.4g}; minimum edge ratio={quality['min_quality']:.4g}")
print(f"x-face periodic candidate pairs={len(periodic_face_nodes(mesh, axis=0))}")
write_calculix(mesh, 'gyroid_voxel_mesh.inp', young_modulus=110000, poisson_ratio=0.34)
