import numpy as np
import pytest
from iamp.meshing.convergence import convergence_report


def test_convergence_report():
    r = convergence_report([100, 400, 1600], [10.0, 9.9, 9.89], tolerance=0.02)
    assert r['converged']
    assert np.isclose(r['relative_changes'][-1], 0.01/9.9)


def test_nonconverged_and_invalid_inputs():
    assert not convergence_report([1,2], [1,2], tolerance=.01)['converged']
    with pytest.raises(ValueError): convergence_report([2,1], [1,1])
    with pytest.raises(ValueError): convergence_report([1], [1])
