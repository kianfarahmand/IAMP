# Numerical verification and evidence policy

This policy defines the minimum evidence language for IAMP documentation and releases.

## Evidence levels

### A. Software correctness tests
Tests establish that specified code paths behave as expected for selected inputs. Report test count, command, Python version, dependency versions, and platform.

### B. Analytical and manufactured-solution verification
Compare numerical outputs against known solutions or deliberately constructed cases. Report equations, parameters, expected values, numerical values, tolerances, and errors.

### C. Discretisation and convergence
Vary mesh resolution, element order, domain size, and relevant solver tolerances systematically. Report the refinement sequence and observed convergence; do not infer convergence from a helper function alone.

### D. Independent numerical verification
Compare with a genuinely independent implementation or external solver. Identify shared assumptions, discretisation differences, solver versions, and comparison metrics. Exporting an input file is not solver verification.

### E. Experimental validation
Compare predictions with traceable experimental data. Document material state, manufacturing route, geometry, test method, uncertainty, and data provenance.

## Minimum reporting for homogenisation

A homogenisation report should include:
- material constitutive law and parameters;
- geometry definition, level-set convention, and volume fraction;
- mesh type, element formulation, mesh size, and quality metrics;
- periodic boundary-condition formulation and pairing tolerances;
- macro-strain cases and tensor/Voigt convention;
- reaction/energy or volume-average method used to obtain effective stiffness;
- symmetry and positive-definiteness checks where applicable;
- mesh convergence and comparison with independent results.

## Language discipline

Use terms such as "implemented", "unit-tested", "analytically verified", "mesh-converged", "independently verified", and "experimentally validated" only when the corresponding evidence exists and is recorded.
