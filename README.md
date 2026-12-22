# IAMP — Intelligent Architected Materials Platform

IAMP is a research-oriented software platform for the computational design, geometric representation, meshing, simulation, and data-driven analysis of architected materials, with an initial emphasis on triply periodic minimal surface (TPMS) and related lattice architectures.

The project is intended to connect mathematically defined architectures with reproducible numerical analysis and, progressively, data-driven cross-architecture generalisation. It is not intended to be only a geometry generator.

## Project status

**Repository bootstrap in progress.** This public repository is being established as the canonical development home for IAMP.

The project history discussed before repository creation includes releases labelled v0.7.0–v0.12.0. Those releases were reported to pass their respective automated test suites (16, 20, 25, 29, 34, and 39 tests). This historical report is not, by itself, a substitute for the original source archives or an independent scientific validation. The original release archives have been located in the project Library, including the audited v0.12.0 baseline. However, the available file service currently denies raw-byte materialisation of those Project files, so the source tree has not yet been imported into this repository. This bootstrap commit therefore does not claim to contain or reproduce v0.12.0.

The v0.1–v0.6 source releases have not been independently audited in the available project record. See [the release audit](docs/project/RELEASE_AUDIT.md) for the evidence boundary and known limitations.

## Established design decisions

- **Geometry representation:** implicit mathematical functions and level sets.
- **Simulation strategy:** a primary implementation accompanied by independent verification.
- **Initial numerical scope:** periodic homogenisation and finite-specimen simulation.
- **Initial architectures:** Gyroid, Diamond, Primitive, and Octet.
- **AI representation:** both engineered descriptors and 3D representations.
- **Initial research emphasis:** cross-architecture generalisation rather than performance on a single architecture alone.

These are project-level design decisions. Their implementation status must be established by source inspection and tests, not inferred from this list.

## Intended development areas

1. Mathematical definitions and parameterisation of architectures.
2. Level-set evaluation, solid/sheet interpretation, and geometric diagnostics.
3. Surface and volume meshing, with mesh-quality and convergence reporting.
4. Periodic boundary conditions and effective-property calculations.
5. Finite-specimen analyses and comparison with periodic-cell results.
6. Independent verification against analytical cases and, where available, external solvers.
7. Reproducible datasets, descriptors, and cross-architecture machine-learning workflows.

## Scientific integrity

IAMP distinguishes among:
- software tests;
- analytical verification;
- numerical convergence studies;
- independent solver comparisons; and
- experimental validation.

Passing unit tests does not establish that a finite-element formulation is physically correct. Exporting an input deck does not establish that it has been executed successfully in the target solver. A convergence utility does not imply that refinement studies have been run automatically.

Claims about accuracy, convergence, solver compatibility, or physical validation must identify the evidence supporting them.

## Repository layout

The repository is being bootstrapped. The intended layout is:

```text
IAMP/
├── .github/workflows/       # Continuous integration
├── docs/
│   ├── project/             # Scope, audit, and project decisions
│   └── development/         # Implementation and verification notes
├── examples/                # Reproducible examples
├── src/iamp/                # Python package
└── tests/                   # Automated tests
```

The source package and historical implementation will be imported only after the original release files are available for inspection.

## Development setup

The Python package implementation is not yet present in this bootstrap commit. Once the source package and packaging metadata have been imported, installation and test commands will be documented here and in the contributor guide.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Scientific changes should include tests and clearly state the level of verification performed.

## Licence

The intended licence is MIT, subject to confirmation against the original project licence file before source import. See [LICENSE](LICENSE).

## Citation

Citation metadata is provided in [CITATION.cff](CITATION.cff). Please cite a versioned release when one is available.
