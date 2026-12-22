"""Numerical comparison helpers for independent FE verification."""
from __future__ import annotations
import numpy as np


def compare_stiffness(reference, candidate, symmetry_tolerance=1e-8):
    """Compare two 6x6 effective stiffness matrices without hiding errors.

    The relative Frobenius error is normalised by the reference norm. Reports
    symmetry errors and eigenvalues; it does not assert either result is
    physically correct or that the solvers are independent.
    """
    a = np.asarray(reference, dtype=float)
    b = np.asarray(candidate, dtype=float)
    if a.shape != (6, 6) or b.shape != (6, 6):
        raise ValueError("both stiffness matrices must have shape (6,6)")
    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):
        raise ValueError("stiffness matrices must contain finite values")
    norm = float(np.linalg.norm(a))
    if norm <= np.finfo(float).eps:
        raise ValueError("reference stiffness matrix must have non-zero norm")
    sym_a = float(np.linalg.norm(a-a.T) / max(np.linalg.norm(a), np.finfo(float).eps))
    sym_b = float(np.linalg.norm(b-b.T) / max(np.linalg.norm(b), np.finfo(float).eps))
    return {"relative_frobenius_error": float(np.linalg.norm(b-a)/norm),
            "max_absolute_error": float(np.max(np.abs(b-a))),
            "reference_symmetry_error": sym_a,
            "candidate_symmetry_error": sym_b,
            "reference_eigenvalues_symmetric_part": np.linalg.eigvalsh((a+a.T)/2).tolist(),
            "candidate_eigenvalues_symmetric_part": np.linalg.eigvalsh((b+b.T)/2).tolist(),
            "symmetry_tolerance": float(symmetry_tolerance),
            "both_symmetric_within_tolerance": bool(sym_a <= symmetry_tolerance and sym_b <= symmetry_tolerance)}
