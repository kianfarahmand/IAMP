# Verification policy

IAMP distinguishes software tests, numerical verification, independent solver comparison, experimental validation and engineering qualification. These are different evidence levels and must not be conflated.

## Evidence levels

1. **Software tests:** unit and integration tests for functions, data structures, exports and known analytical cases.
2. **Numerical verification:** mesh/resolution studies, conservation checks, conditioning and sensitivity analysis, and documented benchmark cases.
3. **Independent computational verification:** comparison with a genuinely separate implementation or solver using matched geometry, material data, boundary conditions and refinement criteria.
4. **Experimental validation:** comparison with traceable experimental data, including uncertainty and specimen/manufacturing details.
5. **Engineering qualification:** application-specific acceptance criteria and documented review appropriate to the intended use.

Passing a lower level does not imply that a higher level has been achieved.

## Required reporting

Every numerical result intended for publication should identify the IAMP commit or release, Python and dependency versions, geometry parameters, sampling/mesh resolution, element types, material constants and units, boundary conditions, solver configuration, convergence evidence, and known limitations. Preserve failed as well as successful runs when reporting a benchmark campaign.

## Claims policy

Do not describe a workflow as independently verified unless the independent run has actually been executed and its inputs and outputs are available. Do not describe a mesh as smooth-boundary conformal when it follows a voxel mask. Do not describe a convergence helper as an automated convergence campaign. Do not imply experimental validation without relevant experimental comparison.
