import numpy as np
import pytest
from iamp.geometry.tpms import tpms_field, tpms_solid, tpms_sheet, tpms_network
from iamp.geometry.lattice import octet_lattice

@pytest.mark.parametrize('kind', ['gyroid', 'diamond', 'primitive'])
def test_tpms_fields_and_masks(kind):
    x,y,z,phi = tpms_field(kind, shape=(9,10,11))
    assert phi.shape == (9,10,11)
    assert np.isfinite(phi).all()
    solid = tpms_solid(phi)
    assert solid.dtype == bool and solid.any() and (~solid).any()
    assert tpms_sheet(phi, 0.1).dtype == bool
    assert tpms_network(phi).shape == phi.shape

def test_tpms_invalid_inputs():
    with pytest.raises(ValueError): tpms_field('unknown')
    with pytest.raises(ValueError): tpms_sheet(np.zeros((2,2,2)), -1)

def test_octet_voxels():
    v = octet_lattice((16,16,16), cell_size=8, strut_radius=1.2)
    assert v.shape == (16,16,16)
    assert v.dtype == bool and v.any()
