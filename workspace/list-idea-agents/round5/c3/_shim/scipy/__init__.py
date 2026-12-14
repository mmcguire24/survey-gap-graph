"""Minimal stand-in for scipy (not installed in this container; the brief forbids pip install).
Only scipy.optimize.linprog is provided, by a dense two-phase simplex with Bland's rule (see optimize.py).
Validated in c3/validate_shim.py against closed forms and earlier-round engine numbers."""
