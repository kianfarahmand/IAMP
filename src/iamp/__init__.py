"""IAMP: Intelligent Architected Materials Platform."""
__version__ = "0.12.0"

from .geometry.tpms import tpms_field, tpms_solid, tpms_sheet, tpms_network
from .geometry.lattice import octet_lattice
from .meshing.tetra import voxel_to_tetra, TetraMesh, tetra_quality
from .meshing.calculix import write_calculix
from .meshing.implicit_volume import tpms_to_tetra
from .meshing.topology import boundary_faces, tetra_boundary_surface, tetra_topology
from .meshing.gmsh import write_gmsh

__all__ = ["tpms_field", "tpms_solid", "tpms_sheet", "tpms_network",
           "octet_lattice", "voxel_to_tetra", "TetraMesh", "tetra_quality",
           "write_calculix", "tpms_to_tetra", "boundary_faces",
           "tetra_boundary_surface", "tetra_topology", "write_gmsh", "isotropic_stiffness", "periodic_homogenize",
           "SurfaceMesh", "extract_isosurface", "surface_quality",
           "write_obj", "write_stl", "convergence_report", "periodic_boundary_pairs", "periodic_pair_report",
           "write_periodic_pairs", "compare_stiffness", "build_affine_periodic_equations",
           "write_abaqus_periodic_equations", "__version__"]

from iamp.homogenization import isotropic_stiffness, periodic_homogenize

from .meshing.surface import SurfaceMesh, extract_isosurface, surface_quality, write_obj, write_stl
from .meshing.convergence import convergence_report

from .meshing.periodic import periodic_boundary_pairs, periodic_pair_report, write_periodic_pairs
from .validation import compare_stiffness

from .meshing.periodic_constraints import (build_affine_periodic_equations,
                                             write_abaqus_periodic_equations)
