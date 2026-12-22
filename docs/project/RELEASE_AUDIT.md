# Historical release audit

## Scope and evidence status

This document records the release-audit information available from the project work preceding repository creation. It is an evidence ledger, not a substitute for the original release archives. The original source archives are present in the project Library (including v0.3.0–v0.6.0 and v0.7.0–v0.12.0 archives), but the current file service denies raw-byte materialisation of these Project files. They have therefore not yet been imported or re-audited in this GitHub repository.

## Reported automated test results

| Historical release | Reported test count | Reported result | Current repository status |
|---|---:|---|---|
| v0.1.0–v0.2.0 | Not located | Not independently audited | No archive located in the project Library inventory |
| v0.3.0–v0.6.0 | Archives located | Not independently audited in this repository | ZIPs present in the project Library; raw-byte access currently unavailable |
| v0.7.0 | 16 | Passed | Not yet imported or rerun here |
| v0.8.0 | 20 | Passed | Not yet imported or rerun here |
| v0.9.0 | 25 | Passed | Not yet imported or rerun here |
| v0.10.0 | 29 | Passed | Not yet imported or rerun here |
| v0.11.0 | 34 | Passed | Not yet imported or rerun here |
| v0.12.0 | 39 | Passed | Not yet imported or rerun here |

The counts above are historical results reported during the prior packaging work. They must not be presented as tests executed by GitHub Actions or as independently reproduced tests in this repository.

## Known implementation scope and limitations reported for v0.7–v0.12

- v0.7.0: tetrahedral mesh quality utilities, periodic-node matching, voxel refinement, and CalculiX export.
- v0.8.0: initial periodic small-strain linear-elastic homogenisation.
- v0.9.0: marching-cubes surface extraction, surface diagnostics, OBJ/STL export, and a convergence helper.
- v0.10.0: voxel-conforming tetrahedral volume mesh for TPMS solid/sheet representations, topology diagnostics, and Gmsh 2.2 ASCII export.
- v0.11.0: periodic-boundary node audit and stiffness-matrix comparison helpers.
- v0.12.0: affine-periodic equation generation and Abaqus-compatible include export, with six macro-strain reference nodes, periodic audit, and CSV export.

### Scientific and implementation caveats

1. The TPMS tetrahedral volume mesh was reported to be generated from voxel masks using six tetrahedra per occupied voxel. Its boundary is stair-stepped rather than a smooth conformal boundary.
2. Marching cubes provides triangle-surface extraction; it is not a tetrahedral volume-meshing method.
3. The Gmsh 2.2 exporter writes an existing tetrahedral mesh. It does not invoke Gmsh as a meshing engine.
4. Periodic equation export was generated, but execution in Abaqus or CalculiX was not established by the reported package tests.
5. Homogenisation was reported to include an analytical homogeneous-cube verification. Independent finite-element verification of porous TPMS architectures was not established.
6. The convergence helper evaluates user-provided data; it does not automatically execute a mesh-refinement study.

## Packaging observations

- The v0.11.0 archive was reported to contain a redundant nested directory.
- The v0.12.0 package metadata and Python package initializer reportedly identified version 0.12.0, while the README heading and some documentation headings/roadmap wording were stale. These inconsistencies were reportedly corrected in a consolidated baseline.
- The consolidated baseline was reported to have 43 files and a passing test suite of 39 tests. The audited baseline ZIP is catalogued in the project Library as IAMP_v0.12.0_audited_baseline.zip (46,168 bytes); its previously recorded SHA-256 is ab1cd64ad2896bbbfb5067f7cccd04e46da6c89f71a14848262d53518ec940ba. The archive is not yet imported into GitHub because raw-byte materialisation is currently unavailable. Verify the checksum again after obtaining the file bytes.

## Required actions before declaring a verified repository baseline

1. Obtain raw bytes for the archived v0.12.0 baseline ZIP and verify its recorded SHA-256.
2. Extract it into a clean temporary directory and inspect every file.
3. Compare the extracted tree with this repository; preserve provenance and avoid silently rewriting history.
4. Re-run the package test suite in a clean environment and record interpreter/dependency versions and commands.
5. Run compilation, packaging, and archive-integrity checks.
6. Import the verified source and tests in a dedicated commit, then create a version tag only after the repository state is verified.
7. Keep software tests, analytical verification, numerical convergence, independent solver comparisons, and experimental validation as separate evidence categories.

## Audit conclusion

The historical record supports saying that v0.7.0–v0.12.0 were previously reported to pass package-level automated tests. It does not support saying that this newly created GitHub repository currently contains those releases, that v0.1.0–v0.6.0 were audited, or that the reported tests establish physical validity or independent solver verification.
