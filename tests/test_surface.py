import numpy as np
import pytest
from iamp.meshing.surface import extract_isosurface, surface_quality, write_obj, write_stl, SurfaceMesh


def test_sphere_isosurface_closed_and_positive_area():
    n = 25
    x = np.linspace(-1, 1, n); X,Y,Z = np.meshgrid(x,x,x,indexing='ij')
    field = X*X + Y*Y + Z*Z
    mesh = extract_isosurface(field, level=0.55, spacing=(x[1]-x[0],)*3, origin=(-1,)*3)
    q = surface_quality(mesh)
    assert len(mesh.faces) > 100
    assert q['total_area'] > 0
    assert q['boundary_edges'] == 0
    assert q['nonmanifold_edges'] == 0
    assert q['watertight']
    assert np.all(q['area'] > 0)


def test_surface_exports(tmp_path):
    v = np.array([[0,0,0],[1,0,0],[0,1,0]], float)
    m = SurfaceMesh(v, np.array([[0,1,2]]))
    obj = write_obj(m, tmp_path/'mesh.obj'); stl = write_stl(m, tmp_path/'mesh.stl')
    assert 'f 1 2 3' in obj.read_text()
    assert 'facet normal' in stl.read_text()


def test_invalid_surface_inputs():
    with pytest.raises(ValueError): extract_isosurface(np.zeros((2,2,2)), level=1)
    with pytest.raises(ValueError): extract_isosurface(np.zeros((2,2,2)), spacing=(1,0,1))
    with pytest.raises(ValueError): SurfaceMesh(np.zeros((2,3)), np.array([[0,1,3]]))
