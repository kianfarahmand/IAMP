# Validation protocol

## Current automated checks

- TPMS implicit fields and threshold masks: finite values and expected array shapes.
- Voxel-to-C3D4 conversion: volume conservation for elementary voxel blocks.
- Tetrahedral quality and periodic-face correspondence: basic consistency checks.
- Periodic homogenisation: homogeneous-solid cube reproduces the analytical isotropic constitutive tensor.
- Isosurface extraction: sampled sphere yields a closed triangle surface with no boundary or non-manifold edges.
- Surface export: OBJ/STL syntax smoke checks.
- Convergence helper: relative-change calculations and input validation.

## Required research validation before publication or engineering use

1. Perform resolution studies for each TPMS family, level set, thickness, and unit-cell count.
2. Compare volume fraction and surface area against increasingly fine sampling; report the actual sampling spacing.
3. For homogenisation, compare effective stiffness against an independent FE implementation (e.g. CalculiX or a separately configured solver) using identical geometry, material constants, periodic constraints, and mesh refinement.
4. Check energy consistency, symmetry, positive definiteness where physically expected, and boundary-condition implementation.
5. Document solver versions, element types, tolerances, mesh statistics, and all failed runs.

The `convergence_report` helper only calculates relative changes between supplied scalar results. It does not generate meshes or prove convergence. `surface_quality` detects edge-incidence defects but does not establish geometric accuracy or self-intersection freedom. A marching-cubes surface is a triangle boundary representation; it is **not** a conformal tetrahedral volume mesh. STL also does not preserve shared node identities. Independent solver verification has not been executed by this repository build.


## v0.10 volume-mesh validation notes

The TPMS volume generator evaluates the implicit field at voxel centres and then decomposes occupied voxels into six C3D4 tetrahedra. This guarantees a conforming tetrahedralisation of the voxel mask but does not fit the exact smooth zero/level set. The exterior-face extractor identifies faces with one incident tetrahedron; topology diagnostics report connected components and faces with more than two incident tetrahedra. Gmsh export is ASCII v2.2 with first-order tetrahedra (element type 4).

Before scientific use, perform resolution studies on volume fraction and effective properties, inspect tetra quality, check periodic opposite-face node correspondence, and independently compare selected cases with a separately configured FE solver. No independent FE cross-verification is claimed by this release.


## Independent stiffness comparison (v0.11.0)

`iamp.validation.compare_stiffness(reference, candidate)` reports relative Frobenius error, maximum absolute error, symmetry errors and eigenvalues of each symmetric part. Supply matrices from genuinely separate solver implementations for an independent comparison. The helper does not run either solver, certify correctness, or define acceptance thresholds.

`periodic_boundary_pairs(nodes)` checks matching transverse node coordinates on all opposite faces. Its CSV output records node correspondence only; users must still impose appropriate affine-periodic equations in their FE solver.

## Affine-periodic equation generation (v0.12.0)

`build_affine_periodic_equations(nodes)` combines opposite-face pairs into periodic equivalence classes. It chooses one representative per class and writes three scalar displacement equations for every other node in that class. This avoids separately constraining every face pair, which would duplicate edge/corner constraints. The macro displacement jump uses the engineering-Voigt order `[xx, yy, zz, yz, xz, xy]`, with tensorial shear equal to half the engineering shear strain.

`write_abaqus_periodic_equations(nodes, path)` writes six auxiliary reference nodes and Abaqus `*EQUATION` statements. DOF 1 on those six nodes represents the six macroscopic engineering strain components in the documented order. The include does **not** prescribe reference-node values, create analysis steps, apply material properties, or run Abaqus/CalculiX. Configure six independent unit-strain cases (or the required loading combinations) in the solver and calculate volume-averaged stresses. Node labels in the generated equations are row index + 1; this must match the node labels in the imported mesh. Validate a simple homogeneous cube in the target solver before applying the method to porous TPMS meshes.

The equations have automated algebraic and export-format tests, but no external Abaqus or CalculiX execution is claimed in this release. The underlying v0.10 volume mesh remains voxel-conforming rather than smooth-boundary conformal.
