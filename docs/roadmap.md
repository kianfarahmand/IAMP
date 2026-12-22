# Roadmap

This roadmap distinguishes implemented foundations from research and engineering work that remains open. Items below v0.12.0 are plans, not existing capabilities.

## Implemented through v0.12.0

- **v0.3–v0.4:** initial Gyroid-focused geometry/configuration foundation and unified architecture-engine direction.
- **v0.5–v0.6:** expanded TPMS and Octet geometry, voxel realisation, surface extraction foundations, periodic solid masks and geometric-integrity checks.
- **v0.7:** reorganised package foundation, tetrahedral mesh-quality checks, periodic node pairing, voxel refinement and CalculiX export.
- **v0.8:** initial periodic small-strain linear-elastic homogenisation implementation.
- **v0.9:** marching-cubes triangle-surface extraction, surface diagnostics/export and scalar convergence reporting.
- **v0.10:** voxel-mask-conforming TPMS tetrahedral volume meshes, exterior-boundary extraction, topology diagnostics and Gmsh 2.2 export.
- **v0.11:** periodic boundary-node audit and effective-stiffness comparison utilities.
- **v0.12:** affine-periodic displacement-equation generation and Abaqus-compatible include export.

## Next milestone: v0.13.0 — reproducible numerical verification\n\nThe proposed v0.13.0 scope is documented in [the verification plan](development/V0.13_VERIFICATION_PLAN.md). It prioritises benchmark definitions, affine-periodic constraint verification, numerical diagnostics, reproducible reports and an external FE solver run. These are planned tasks, not current capabilities.\n\n## Priority research and engineering work

1. **Smooth-boundary conformal volume meshing:** implement or integrate a documented implicit-surface-conforming tetrahedral meshing pipeline, with quality and topology controls.
2. **Independent FE verification:** execute matched benchmark cases in a separately configured solver; retain solver inputs, versions, logs, mesh statistics and results.
3. **Periodic-constraint verification:** test generated equations in a target solver, beginning with a homogeneous cube and then porous periodic RVEs; verify reference-node conventions and load-step setup.
4. **Automated mesh-convergence campaigns:** connect mesh generation, solver execution and result extraction rather than relying only on the current scalar comparison helper.
5. **Finite-specimen workflows:** define specimen geometry, boundary conditions and comparison against periodic-cell predictions.
6. **Broader material models:** add anisotropic and nonlinear constitutive behaviour only with appropriate verification cases.
7. **Architecture-general descriptors and learning:** develop reproducible geometric descriptors and 3D representations, then evaluate cross-architecture generalisation across Gyroid, Diamond, Primitive and Octet families.
8. **Experimental correlation:** define data provenance and benchmark protocols for comparing predictions with measured material behaviour.

## Research direction

The intended long-term direction is an extensible platform connecting implicit architecture definition, geometry realisation, verified simulation, descriptors and AI-assisted structure–property modelling. The current v0.12.0 code is an early computational foundation; it does not yet implement the complete platform described by that direction.
