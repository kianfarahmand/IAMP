# Contributing to IAMP

Thank you for considering a contribution. IAMP is a scientific software project; reproducibility and technically precise claims are essential.

## Before contributing

- Open or review an issue describing the problem, proposed change, and expected behaviour.
- For mathematical or numerical changes, include the governing equations, conventions, assumptions, and references where relevant.
- Keep changes focused and avoid mixing unrelated refactors with scientific changes.

## Code expectations

- Use clear names and type hints where they improve maintainability.
- Keep numerical conventions explicit: units, coordinate systems, tensor ordering, sign conventions, tolerances, and boundary conditions.
- Avoid hidden global state and undocumented defaults.
- Preserve deterministic behaviour where practical; expose and record random seeds when stochastic methods are used.
- Do not silently change the meaning of existing parameters or stored data.

## Tests and verification

Every change should include appropriate tests. Distinguish:
1. unit and regression tests;
2. analytical or manufactured-solution verification;
3. mesh/domain convergence studies;
4. independent solver or independent implementation comparisons; and
5. experimental validation.

A passing unit test is not a substitute for the other forms of evidence. Tests involving external solvers must state the solver and version and should be clearly marked when optional.

## Documentation

Update relevant documentation, examples, and changelog entries. State limitations and known failure modes. Never claim that a solver deck has been executed unless the execution and result are recorded.

## Pull requests

A useful pull request includes:
- problem and motivation;
- summary of the implementation;
- mathematical/numerical details;
- tests run and their environment;
- validation evidence and remaining limitations;
- compatibility or migration notes.
