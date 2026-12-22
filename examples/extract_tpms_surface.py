"""Extract and export a smooth triangle isosurface from a sampled Gyroid field."""
import numpy as np
from iamp.geometry.tpms import tpms_field
from iamp.meshing.surface import extract_isosurface, surface_quality, write_obj, write_stl

n = 64
bounds = ((0, 2*np.pi),)*3
x, y, z, phi = tpms_field('gyroid', shape=(n,n,n), bounds=bounds)
mesh = extract_isosurface(phi, level=0.0,
    spacing=(2*np.pi/(n-1),)*3, origin=(0,0,0))
report = surface_quality(mesh)
print({k: report[k] for k in ('total_area','boundary_edges','nonmanifold_edges','watertight')})
write_obj(mesh, 'gyroid_surface.obj')
write_stl(mesh, 'gyroid_surface.stl')
