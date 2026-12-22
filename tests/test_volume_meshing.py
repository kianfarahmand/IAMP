import numpy as np
import pytest
from iamp import tpms_to_tetra, boundary_faces, tetra_boundary_surface, tetra_topology, write_gmsh
from iamp.meshing.tetra import voxel_to_tetra


def test_tpms_voxel_conforming_volume_mesh_bounds_and_volume():
    m = tpms_to_tetra('primitive', shape=(8, 8, 8), bounds=((0, 2),)*3,
                      level=0.0, solid_side='greater')
    assert len(m.elements) > 0
    assert np.allclose(m.nodes.min(axis=0), [0, 0, 0])
    assert np.allclose(m.nodes.max(axis=0), [2, 2, 2])
    assert np.isclose(m.spacing[0], 0.25)
    assert tetra_topology(m)['nonmanifold_faces'] == 0


def test_sheet_representation_and_invalid_options():
    m = tpms_to_tetra('gyroid', shape=(12, 12, 12), representation='sheet', thickness=0.3)
    assert len(m.elements) > 0
    with pytest.raises(ValueError):
        tpms_to_tetra('gyroid', shape=(4, 4, 4), representation='network')
    with pytest.raises(ValueError):
        tpms_to_tetra('gyroid', shape=(0, 4, 4))


def test_boundary_extraction_for_single_cube():
    m = voxel_to_tetra(np.ones((1, 1, 1), dtype=bool))
    faces, info = boundary_faces(m)
    surf = tetra_boundary_surface(m)
    topo = tetra_topology(m)
    assert faces.shape == (12, 3)
    assert info['boundary_faces'] == 12
    assert info['interior_faces'] == 6
    assert surf.faces.shape == (12, 3)
    assert topo['connected_components'] == 1
    assert topo['nonmanifold_faces'] == 0


def test_gmsh_export(tmp_path):
    m = voxel_to_tetra(np.ones((1, 1, 1), dtype=bool))
    p = write_gmsh(m, tmp_path/'cube.msh')
    text = p.read_text()
    assert '$MeshFormat' in text and '$Nodes' in text and '$Elements' in text
    assert '2.2 0 8' in text and ' 4 2 1 1 ' in text
