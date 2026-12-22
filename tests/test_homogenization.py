import numpy as np
import pytest
from iamp.meshing.tetra import voxel_to_tetra
from iamp.homogenization import isotropic_stiffness, periodic_homogenize


def test_isotropic_stiffness_engineering_voigt():
    D = isotropic_stiffness(1000, 0.25)
    assert D.shape == (6, 6)
    assert np.allclose(D, D.T)
    assert np.all(np.linalg.eigvalsh(D) > 0)
    assert np.isclose(D[3, 3], 400.0)


def test_periodic_homogenization_full_cube_matches_constituent():
    pytest.importorskip("scipy")
    m = voxel_to_tetra(np.ones((2, 2, 2), dtype=bool), spacing=(0.5, 0.5, 0.5))
    got = periodic_homogenize(m, young_modulus=1200, poisson_ratio=0.28)
    expected = isotropic_stiffness(1200, 0.28)
    assert np.allclose(got, expected, rtol=1e-8, atol=1e-7)


def test_periodic_homogenization_details():
    pytest.importorskip("scipy")
    m = voxel_to_tetra(np.ones((1, 1, 1), dtype=bool))
    d = periodic_homogenize(m, return_details=True)
    assert np.isclose(d["volume_fraction"], 1.0)
    assert d["effective_stiffness"].shape == (6, 6)


def test_invalid_elastic_constants():
    with pytest.raises(ValueError):
        isotropic_stiffness(0, 0.3)
