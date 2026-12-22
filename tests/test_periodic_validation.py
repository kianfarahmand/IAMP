import numpy as np
import pytest
from iamp.meshing.periodic import periodic_boundary_pairs, periodic_pair_report, write_periodic_pairs
from iamp.validation import compare_stiffness


def cube_nodes():
    return np.array([[x,y,z] for x in (0.,1.) for y in (0.,1.) for z in (0.,1.)])


def test_cube_periodic_pairs_all_axes():
    pairs = periodic_boundary_pairs(cube_nodes())
    assert {k: len(v) for k,v in pairs.items()} == {0:4,1:4,2:4}
    for axis, pp in pairs.items():
        assert np.allclose(cube_nodes()[pp[:,1],axis], 1.)
        assert np.allclose(cube_nodes()[pp[:,0],axis], 0.)


def test_report_and_csv(tmp_path):
    report = periodic_pair_report(cube_nodes())
    assert report["status"] == "matched"
    assert report["total_face_pairs"] == 12
    p = write_periodic_pairs(cube_nodes(), tmp_path/"pairs.csv")
    assert p.exists() and len(p.read_text().splitlines()) == 13


def test_mismatched_face_pattern_rejected():
    xyz = cube_nodes().copy()
    xyz[0,1] = 0.2
    with pytest.raises(ValueError):
        periodic_boundary_pairs(xyz)


def test_stiffness_comparison_exact_and_perturbed():
    a = np.diag([10.,11.,12.,4.,5.,6.])
    exact = compare_stiffness(a, a.copy())
    assert exact["relative_frobenius_error"] == 0
    b = a.copy(); b[0,0] *= 1.01
    report = compare_stiffness(a,b)
    assert report["relative_frobenius_error"] > 0
    assert report["both_symmetric_within_tolerance"]


def test_stiffness_shape_validation():
    with pytest.raises(ValueError):
        compare_stiffness(np.eye(3), np.eye(3))
