"""Data analysis helpers for ROSE's Science/Research agents.

Thin wrappers around pandas/numpy/scipy for common analysis tasks, meant to
be called from within the Python sandbox or directly by agents.
"""

from typing import List, Optional


def summarize_dataframe(csv_content: str) -> dict:
    """Load CSV text into a pandas DataFrame and return summary statistics."""
    import io
    import pandas as pd

    df = pd.read_csv(io.StringIO(csv_content))
    return {
        "shape": list(df.shape),
        "columns": list(df.columns),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "describe": df.describe(include="all").to_dict(),
        "null_counts": df.isnull().sum().to_dict(),
    }


def linear_regression(x: List[float], y: List[float]) -> dict:
    """Fit a simple linear regression y = m*x + b using numpy/scipy and
    return the fit parameters plus goodness-of-fit statistics."""
    import numpy as np
    from scipy import stats

    x_arr = np.array(x, dtype=float)
    y_arr = np.array(y, dtype=float)
    slope, intercept, r_value, p_value, std_err = stats.linregress(x_arr, y_arr)
    return {
        "slope": float(slope),
        "intercept": float(intercept),
        "r_squared": float(r_value ** 2),
        "p_value": float(p_value),
        "std_err": float(std_err),
    }


def descriptive_stats(values: List[float]) -> dict:
    """Return mean, median, std, min, max, and quartiles for a numeric series."""
    import numpy as np

    arr = np.array(values, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "std": float(np.std(arr)),
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "q1": float(np.percentile(arr, 25)),
        "q3": float(np.percentile(arr, 75)),
    }
