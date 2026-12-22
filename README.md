# IAMP — Intelligent Architected Materials Platform

IAMP is an open-source research software foundation for implicit architected-material geometry, voxel-derived tetrahedral meshes, periodic-boundary processing, and early-stage computational homogenisation workflows.

**Current audited source baseline: v0.12.0** · Python ≥ 3.9 · MIT License

> IAMP is a research platform under active development. Automated tests demonstrate software-level checks; they do not constitute independent finite-element verification, experimental validation, or engineering qualification.

## Current capabilities

- Implicit scalar fields and threshold-based solid, sheet, and network representations for Gyroid, Diamond, and Primitive TPMS families.
- Octet lattice generation.
- Voxel-derived first-order tetrahedral meshes, tetrahedral quality checks, boundary-face extraction, topology diagnostics, and CalculiX/Gmsh export.
- Marching-cubes triangle-surface extraction with OBJ/STL export and surface diagnostics.
- Initial periodic small-strain linear-elastic homogenisation implementation.
- Opposite-face periodic node matching, correspondence audits, CSV export, and effective-stiffness comparison utilities.
- Affine-periodic displacement-equation generation and Abaqus-compatible `*EQUATION` include export.
- A scalar convergence-report helper for results supplied by the user.

See [the architecture](docs/architecture.md), [validation protocol](docs/validation.md), and [roadmap](docs/roadmap.md) for scope and limitations.

## Installation

```bash
python -m pip install -e ".[test,solver,geometry]"
```

The extras are:

- `test`: pytest
- `solver`: SciPy, used by the homogenisation implementation
- `geometry`: scikit-image, used for marching-cubes surface extraction

## Quick start

```python
from iamp import tpms_to_tetra, tetra_topology, write_gmsh

mesh = tpms_to_tetra(
    "gyroid",
    shape=(32, 32, 32),
    bounds=((0, 2 * 3.141592653589793),) * 3,
    representation="sheet",
    thickness=0.15,
)
print(tetra_topology(mesh))
write_gmsh(mesh, "gyroid_sheet.msh")
```

The `shape` argument specifies the number of voxels per axis. The implicit field is sampled at voxel centres. Refine the sampling and assess convergence before using effective properties quantitatively.

## Tests

```bash
pytest -q
```

The v0.12.0 source archive contains 39 automated tests. The release-by-release audit and its limitations are documented in [docs/project/RELEASE_AUDIT.md](docs/project/RELEASE_AUDIT.md).

## Important scientific limitations

1. The tetrahedral volume workflow subdivides occupied voxels into six C3D4 tetrahedra. Its boundary follows the sampled voxel mask, not the exact smooth implicit isosurface.
2. Marching cubes creates a triangle surface; it is not a tetrahedral volume mesher.
3. The homogenisation implementation has an analytical homogeneous-cube test, but porous-architecture results have not been independently cross-verified against a separately configured FE solver in this release.
4. Periodic pairing and affine-periodic equation generation are software utilities. The generated Abaqus include does not prescribe reference-node values, create analysis steps, or execute Abaqus/CalculiX.
5. The convergence helper compares user-supplied values; it does not run simulations or automatically refine meshes.
6. No experimental validation or engineering qualification is claimed.

Read [docs/validation.md](docs/validation.md) before interpreting numerical results.

## Repository structure

```text
src/iamp/       package source
  geometry/     implicit TPMS fields and lattice generation
  meshing/      tetrahedral meshes, surfaces, periodic utilities and exporters
  homogenization.py
  validation.py
tests/          automated software tests
examples/       runnable workflow examples
docs/           architecture, validation, roadmap and release audit
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Scientific claims and numerical changes should include reproducible tests and clearly state what has—and has not—been validated.

## License

MIT. See [LICENSE](LICENSE).
