# IAMP roadmap

This roadmap describes planned work. An item becomes complete only when code, tests, documentation, and evidence are present in the repository.

## Stage 0 — Repository and provenance

- [x] Establish public repository.
- [x] Record project scope and prior release-audit evidence.
- [ ] Recover original v0.12.0 source archive and verify checksum.
- [ ] Import source, tests, examples, and packaging metadata.
- [ ] Re-run tests and packaging checks in a clean environment.
- [ ] Create a reproducible release tag from the verified repository state.

## Stage 1 — Geometry foundation

- [ ] Define stable architecture interfaces and parameter schemas.
- [ ] Implement and test Gyroid, Diamond, and Primitive implicit fields.
- [ ] Implement Octet through an appropriate lattice representation.
- [ ] Define solid/sheet conventions, periodicity, and coordinate units.
- [ ] Calibrate thresholds to target volume fractions.
- [ ] Add geometry diagnostics and analytical/symmetry tests.

## Stage 2 — Meshing

- [ ] Establish mesh data model and metadata.
- [ ] Support surface extraction with geometric diagnostics.
- [ ] Develop robust volume-meshing pathways.
- [ ] Add mesh-quality summaries and failure diagnostics.
- [ ] Add mesh-refinement and convergence study orchestration.
- [ ] Document whether boundaries are voxel-conforming, faceted, or conformal.

## Stage 3 — Mechanics and homogenisation

- [ ] Specify periodic boundary-condition mathematics and sign conventions.
- [ ] Implement periodic node/DOF pairing with tolerance and audit reports.
- [ ] Implement small-strain linear-elastic periodic homogenisation.
- [ ] Verify homogeneous material and analytical limiting cases.
- [ ] Implement finite-specimen analyses.
- [ ] Compare periodic and finite-size results where appropriate.
- [ ] Validate against an independent solver or independently implemented formulation.

## Stage 4 — Reproducible computational experiments

- [ ] Standardise configuration files, units, seeds, and output metadata.
- [ ] Record geometry, mesh, solver, and material provenance.
- [ ] Add automated parameter sweeps and controlled refinement studies.
- [ ] Provide machine-readable reports and reproducible examples.

## Stage 5 — Data and AI

- [ ] Define descriptors with mathematical definitions and versioning.
- [ ] Generate paired descriptor and 3D representations.
- [ ] Define leakage-resistant, architecture-held-out benchmarks.
- [ ] Establish baseline statistical and machine-learning models.
- [ ] Evaluate uncertainty and calibration.
- [ ] Test cross-architecture generalisation and document failure modes.

## Release policy

A release should identify:
- implemented capabilities;
- known limitations;
- tests executed and environment;
- analytical/numerical/independent validation evidence;
- backwards-compatibility changes;
- reproducibility instructions.

Do not promote a roadmap item to complete based only on design discussion.
