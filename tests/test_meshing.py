import numpy as np
from iamp.meshing.tetra import voxel_to_tetra, tetra_quality, periodic_face_nodes, refine_voxels
from iamp.meshing.calculix import write_calculix

def test_single_voxel_six_tets_and_volume():
    m = voxel_to_tetra(np.ones((1,1,1), dtype=bool))
    assert m.nodes.shape == (8,3)
    assert m.elements.shape == (6,4)
    q = tetra_quality(m)
    assert np.isclose(q['volume'].sum(), 1.0)
    assert not q['degenerate'].any()

def test_shared_nodes_for_adjacent_voxels():
    m = voxel_to_tetra(np.ones((2,1,1), dtype=bool))
    assert m.elements.shape == (12,4)
    assert m.nodes.shape == (12,3)  # 3 x 2 x 2 grid vertices
    assert np.isclose(tetra_quality(m)['volume'].sum(), 2.0)

def test_periodic_face_correspondence():
    m = voxel_to_tetra(np.ones((2,2,2), dtype=bool))
    pairs = periodic_face_nodes(m, axis=0)
    assert pairs.shape == (9,2)
    assert np.allclose(m.nodes[pairs[:,0],1:], m.nodes[pairs[:,1],1:])

def test_refine_voxels():
    v = np.array([[[True, False]]])
    r = refine_voxels(v, 2)
    assert r.shape == (2,2,4)
    assert r.sum() == 8

def test_calculix_export(tmp_path):
    m = voxel_to_tetra(np.ones((1,1,1), dtype=bool))
    p = write_calculix(m, tmp_path/'sample.inp')
    s = p.read_text()
    assert '*ELEMENT, TYPE=C3D4' in s
    assert '*NODE' in s and '*ELASTIC' in s
    assert '1, 1, 2, 4, 8' in s

def test_empty_mask_returns_empty_mesh():
    m = voxel_to_tetra(np.zeros((2,2,2), dtype=bool))
    assert m.nodes.shape == (0,3) and m.elements.shape == (0,4)

def test_invalid_spacing_rejected():
    import pytest
    with pytest.raises(ValueError): voxel_to_tetra(np.ones((1,1,1)), spacing=(1,0,1))

def test_quality_is_scale_independent_for_uniform_scaling():
    a = voxel_to_tetra(np.ones((1,1,1)), spacing=(1,1,1))
    b = voxel_to_tetra(np.ones((1,1,1)), spacing=(3,3,3))
    assert np.allclose(tetra_quality(a)['edge_ratio_quality'],
                       tetra_quality(b)['edge_ratio_quality'])

def test_invalid_periodic_axis_rejected():
    import pytest
    m = voxel_to_tetra(np.ones((1,1,1)))
    with pytest.raises(ValueError): periodic_face_nodes(m, axis=3)

def test_invalid_refinement_factor_rejected():
    import pytest
    with pytest.raises(ValueError): refine_voxels(np.ones((1,1,1)), factor=0)

def test_invalid_material_properties_rejected(tmp_path):
    import pytest
    m = voxel_to_tetra(np.ones((1,1,1)))
    with pytest.raises(ValueError): write_calculix(m, tmp_path/'bad.inp', poisson_ratio=0.5)
