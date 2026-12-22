import numpy as np
import pytest
from iamp.meshing.periodic_constraints import (
    build_affine_periodic_equations, write_abaqus_periodic_equations,
    _strain_coefficients,
)


def cube_nodes():
    return np.array([[x, y, z] for x in (0., 1.)
                     for y in (0., 1.) for z in (0., 1.)])


def test_cube_equivalence_class_and_equation_count():
    result = build_affine_periodic_equations(cube_nodes())
    assert result["reference_nodes"] == tuple(range(9, 15))
    assert len(result["equivalence_groups"]) == 1
    assert len(result["equivalence_groups"][0]) == 8
    # Seven non-representative nodes, three displacement components each.
    assert len(result["equations"]) == 21


def test_affine_engineering_shear_convention():
    # u_x = gamma_xy*y/2; u_y = gamma_xy*x/2
    c = _strain_coefficients([2., 4., 0.])
    assert c[0, 5] == pytest.approx(2.)
    assert c[1, 5] == pytest.approx(1.)
    assert c[2, 5] == 0


def test_constraint_equations_include_reference_terms():
    result = build_affine_periodic_equations(cube_nodes())
    eq = next(e for e in result["equations"] if e.node == 2 and e.component == 1)
    assert (2, 1, 1.0) in eq.terms
    assert (1, 1, -1.0) in eq.terms
    assert any(node in result["reference_nodes"] for node, dof, coef in eq.terms)


def test_abaqus_include_written(tmp_path):
    path = tmp_path / "periodic_constraints.inc"
    report = write_abaqus_periodic_equations(cube_nodes(), path)
    content = path.read_text()
    assert path.exists()
    assert "*NODE" in content and "*EQUATION" in content
    assert "engineering Voigt" in content
    assert len(report["equations"]) == 21
    assert all(str(n) in content for n in report["reference_nodes"])


def test_invalid_reference_node_label_rejected():
    with pytest.raises(ValueError):
        build_affine_periodic_equations(cube_nodes(), first_reference_node=4)
