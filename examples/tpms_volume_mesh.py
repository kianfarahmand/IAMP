"""Generate and inspect a voxel-conforming Gyroid sheet volume mesh."""
from iamp import tpms_to_tetra, tetra_quality, tetra_topology, write_gmsh, write_calculix

mesh = tpms_to_tetra(
    "gyroid", shape=(24, 24, 24), bounds=((0.0, 6.283185307179586),) * 3,
    representation="sheet", thickness=0.25,
)
print(tetra_topology(mesh))
quality = tetra_quality(mesh)
print("minimum tetra volume:", quality["min_volume"])
print("minimum edge-ratio quality:", quality["min_quality"])
write_gmsh(mesh, "gyroid_sheet.msh")
write_calculix(mesh, "gyroid_sheet.inp")
