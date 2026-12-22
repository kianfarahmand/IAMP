# IAMP architecture — v0.12.0

## Scope

The current package is a research-oriented Python foundation. It is not yet a general-purpose, independently validated multiscale simulation platform. Its current implementation is organised into four functional layers.

## Software layers

1. **Geometry** (`iamp.geometry`): implicit scalar fields for Gyroid, Diamond and Primitive TPMS; solid, sheet and network masks; and Octet lattice generation.
2. **Meshing and interoperability** (`iamp.meshing`): voxel-derived C3D4 tetrahedralisation, mesh-quality and topology diagnostics, boundary-face extraction, CalculiX and Gmsh export, marching-cubes triangle surfaces, periodic boundary matching, and affine-periodic equation export.
3. **Homogenisation** (`iamp.homogenization`): an initial small-strain linear-elastic periodic homogenisation implementation using tetrahedral elements and six macroscopic strain cases.
4. **Validation utilities** (`iamp.validation`): comparison metrics for supplied effective-stiffness matrices. These utilities do not run a second solver.

## Numerical conventions

- Small-strain linear elasticity.
- Engineering Voigt order: `[xx, yy, zz, yz, xz, xy]`.
- The macroscopic shear basis uses tensorial off-diagonal strain `gamma/2`.
- RVE and constituent material units must be consistent.
- Periodic displacement fluctuations are tied at opposite boundaries in the homogenisation implementation; one master node is fixed to remove rigid translation.

## Geometry and mesh representations

- TPMS geometry is represented by implicit scalar fields and threshold-based masks.
- The v0.10+ volume workflow samples the implicit field at voxel centres and subdivides each occupied voxel into six C3D4 tetrahedra with shared grid nodes. It is conforming to the voxel mask, not to the exact smooth implicit boundary.
- The optional marching-cubes workflow returns a triangle surface mesh. It does not create a volume mesh.
- The Gmsh exporter writes the existing tetrahedral mesh in ASCII v2.2 format; it does not invoke Gmsh as a meshing engine.

## Periodic constraints

Periodic face matches are combined into equivalence classes, including edge and corner intersections. Each class is constrained relative to a representative. Six auxiliary reference nodes carry macroscopic engineering strain amplitudes through their first translational degree of freedom in the Abaqus include export. The calling solver workflow must prescribe those values, configure load steps and calculate the required averaged stresses.

## Independence boundary

The package includes comparison helpers that can compare matrices supplied by separate workflows. It does not itself establish that two solvers are independent, run an external FE solver, or certify numerical correctness. Such claims require documented external runs with matched geometry, material constants, constraints, element choices and convergence criteria.
