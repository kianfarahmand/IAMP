# Contributing to IAMP

Contributions should be reproducible, technically scoped and explicit about verification.

## Development setup

```bash
python -m pip install -e ".[test,solver,geometry]"
python -m pytest -q
```

## Pull requests

- Explain the scientific or engineering motivation and the affected modules.
- Add tests for new behaviour and regression cases for fixed defects.
- Keep geometry, mesh and material units explicit.
- State assumptions and limitations; do not imply solver or experimental validation that has not been performed.
- Update documentation and the changelog when user-visible behaviour changes.
- Include small reproducible examples where useful; avoid committing generated meshes or large result files unless essential.

## Numerical changes

Where applicable, include analytical checks, conservation checks, mesh/resolution sensitivity, and comparison against a genuinely independent implementation. Document the provenance of reference values.
