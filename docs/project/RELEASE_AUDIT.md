# IAMP release archive audit

**Audit basis:** the ten ZIP archives uploaded for this repository baseline. Each archive was extracted separately, its ZIP integrity was checked, and its own test suite was run from its extracted project root in the current Python environment.

## Results

| Archive | Declared version | ZIP integrity | Tests passed |
|---|---:|---:|---:|
| `iamp_starter_v0.3.zip` | 0.3.0 | Pass | 7 |
| `iamp_v0.4_unified_architecture_engine.zip` | 0.3.0 in package metadata | Pass | 15 |
| `iamp_v0.5_geometry_realization_meshing.zip` | 0.5.0 | Pass | 5 |
| `iamp_v0.6_periodic_solids_geometry_integrity(1).zip` | 0.6.0 | Pass | 10 |
| `IAMP_v0.7.0_complete_repository(1).zip` | 0.7.0 | Pass | 16 |
| `IAMP_v0.8.0_complete_repository(1).zip` | 0.8.0 | Pass | 20 |
| `IAMP_v0.9.0_complete_repository(1).zip` | 0.9.0 | Pass | 25 |
| `IAMP_v0.10.0_complete_repository(1).zip` | 0.10.0 | Pass | 29 |
| `IAMP_v0.11.0_complete_repository(1).zip` | 0.11.0 | Pass | 34 |
| `IAMP_v0.12.0_complete_repository(1).zip` | 0.12.0 | Pass | 39 |

**Total:** 200 passing test executions across the ten release archives. These are per-release tests, not 200 distinct tests in the current baseline. v0.12.0 contains 39 tests.

## Historical observations

- v0.3.0 and v0.4.0 share the `Intelligent Architectured Materials Platform` naming and an early Gyroid-oriented project layout. The v0.4 archive's package metadata and README still declare version 0.3.0, despite its archive name identifying v0.4.
- v0.5.0 and v0.6.0 expand the geometry/meshing foundations and use a reorganised module layout. v0.5.0's tests are not a superset of the earlier suite; test counts across releases should not be interpreted as a monotonic measure of coverage.
- From v0.7.0 onward, the project uses the `Intelligent Architected Materials Platform` name and a substantially reorganised `src/iamp` package. The v0.7.0–v0.12.0 line is the direct source lineage for the current package baseline.
- The v0.11.0 archive contains a redundant nested project directory. Its package tests nevertheless pass when run from the actual project root.
- The v0.12.0 archive has a README heading and several inherited sections that still say v0.11.0. Its `pyproject.toml` and `src/iamp/__init__.py` declare 0.12.0. The baseline README, architecture and roadmap have been corrected to describe v0.12.0 and its documented scope.

## Current baseline selection

The repository source baseline is taken from the **v0.12.0 complete repository archive**, because it is the latest uploaded release and its package metadata and source `__version__` both declare 0.12.0. Its 39 tests pass. Historical releases are retained as audit evidence, not copied into the active package tree.

## Scientific and verification limitations

The automated suites establish that the included tests pass in the audit environment. They do not establish:

- correctness for all TPMS families, resolutions, thicknesses or boundary conditions;
- smooth-boundary conformal tetrahedral meshing;
- independent FE solver execution or solver-to-solver agreement for porous architectures;
- execution of the generated Abaqus periodic equations in Abaqus or CalculiX;
- completed mesh-convergence studies or experimental validation.

See [the validation protocol](../validation.md) and [verification policy](../development/VERIFICATION_POLICY.md).

## SHA-256 checksums of uploaded archives

| Archive | SHA-256 |
|---|---|
| `iamp_starter_v0.3.zip` | `18ee91263b7e162d6fcffc3e21e9efe5fd9191d412653a0ef4378f6ce1bf6dd2` |
| `iamp_v0.4_unified_architecture_engine.zip` | `c5c6ef52351d8de5f61b9b6d7c5537f729ed8edbb25805f4b3ce02909aeb2361` |
| `iamp_v0.5_geometry_realization_meshing.zip` | `1572ad6da7fd9b5303c9bffd0d8cf51001ca544c155540208cc62c8bac1de8bb` |
| `iamp_v0.6_periodic_solids_geometry_integrity(1).zip` | `6c883dc1612e68acf232f24c30708ee144be510021117bdb7456cd486821cc43` |
| `IAMP_v0.7.0_complete_repository(1).zip` | `8ca993e2fd81d37286ea1a9045c2a0b8f107d1d12202e1a6ed0ce0b8e745a238` |
| `IAMP_v0.8.0_complete_repository(1).zip` | `77dab4b9da39089711c5b104f80103d0279fc0b26292b9482412c5a56b6fecb6` |
| `IAMP_v0.9.0_complete_repository(1).zip` | `8e1f74cf2d5e46a8b46ac53cda9282b3db3ad206627b50deffb67f552699e6b4` |
| `IAMP_v0.10.0_complete_repository(1).zip` | `7745a8c01ed32c883a6f9373e455a97b50c088ad5195911e970e8dd0e19f8611` |
| `IAMP_v0.11.0_complete_repository(1).zip` | `ef0a167202defccbe544af2e979f576f967c8173994b709863ab41703d2d9f15` |
| `IAMP_v0.12.0_complete_repository(1).zip` | `dfc5bf0da39b5aa6edc29d2a390e72f035286ef13575e64434ac83099b353e6b` |
