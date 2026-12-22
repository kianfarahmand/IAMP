# Changelog

## 0.12.0
- Added affine-periodic displacement equation generation from periodic node equivalence classes.
- Added Abaqus-compatible include export with six macro-strain reference nodes.
- Added independent equivalence-class constraints to avoid redundant edge/corner pair equations.
- Documented reference-node loading convention and verification limitations.

- Added strict three-axis periodic boundary node matching, audit reporting and CSV export.
- Added effective stiffness matrix comparison metrics for independent verification workflows.
- Clarified that node-pair correspondence is not itself a periodic constraint implementation and that no external solver run is claimed.

## 0.11.0
- Added strict three-axis periodic boundary node matching, audit reporting and CSV export.
- Added effective stiffness matrix comparison metrics for independent verification workflows.
- Clarified that these utilities do not execute an independent solver.

## 0.10.0
- Added voxel-conforming TPMS tetrahedral RVE generation for solid and sheet regions.
- Added exterior tetrahedral face extraction and connected-component/non-manifold topology diagnostics.
- Added Gmsh 2.2 ASCII tetrahedral export.
- Clarified that volume boundaries conform to the sampled voxel mask, not the exact smooth implicit surface.


## 0.9.0
- Added optional marching-cubes extraction of implicit scalar-field triangle surfaces.
- Added triangle surface diagnostics: area, edge-ratio quality, degenerate faces, boundary/non-manifold edge counts, watertight edge-incidence flag, and signed volume diagnostic.
- Added OBJ and ASCII STL export.
- Added solver-agnostic scalar mesh-convergence reporting.
- Added surface extraction and convergence tests/examples.
- Explicitly documented that surface extraction is not conformal tetrahedral volume meshing and independent FE verification remains pending.

## 0.8.0
- Added initial periodic small-strain linear-elastic homogenisation implementation.

## 0.7.0
- Added tetrahedral mesh quality, periodic node pairing, voxel refinement and CalculiX export.
