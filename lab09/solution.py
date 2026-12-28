import numpy as np


def make_hours() -> list[int]:
    """Return vector [0, 3, 6, 9, 12, 15, 18, 21] using np.arange."""
    return np.arange(0, 24, 3).tolist()


def vector_report(values: list[float]) -> dict:
    """Return dict with third, last, slice 2:6, every second, and reversed."""
    arr = np.asarray(values, dtype=float)
    return {
        "third": float(arr[2]),
        "last": float(arr[-1]),
        "middle": arr[2:6].tolist(),
        "every_second": arr[::2].tolist(),
        "reversed": arr[::-1].tolist(),
    }
