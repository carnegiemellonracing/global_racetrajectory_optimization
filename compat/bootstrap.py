"""
Compatibility patches for modern Python and package versions.

trajectory_planning_helpers 0.79 pins quadprog==0.1.7 (broken on Python 3.12+)
and its spline_approximation module fails with recent SciPy releases.
"""

import numpy as np
from scipy import interpolate, optimize, spatial


def _patched_dist_to_p(t_glob: np.ndarray, path: list, p: np.ndarray) -> float:
    s = interpolate.splev(t_glob, path)
    return spatial.distance.euclidean(np.asarray(p).ravel(), np.asarray(s).ravel())


def _patched_spline_approximation(*args, **kwargs):
    import trajectory_planning_helpers.spline_approximation as spline_approximation

    original_fmin = optimize.fmin

    def fmin_scalar(*fmin_args, **fmin_kwargs):
        result = original_fmin(*fmin_args, **fmin_kwargs)
        return float(np.asarray(result).ravel()[0])

    optimize.fmin = fmin_scalar
    try:
        return spline_approximation._original_spline_approximation(*args, **kwargs)
    finally:
        optimize.fmin = original_fmin


def apply_patches() -> None:
    import trajectory_planning_helpers.spline_approximation as spline_approximation

    if getattr(spline_approximation, "_compat_patched", False):
        return

    spline_approximation.dist_to_p = _patched_dist_to_p
    spline_approximation._original_spline_approximation = spline_approximation.spline_approximation
    spline_approximation.spline_approximation = _patched_spline_approximation
    spline_approximation._compat_patched = True
