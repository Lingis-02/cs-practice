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

def change_vector(values: list[float]) -> list[float]:
    """Work on a copy: set indices 2-4 to 99, then every second element to -1."""
    arr = np.asarray(values, dtype=float).copy()
    arr[2:5] = 99          # indices 2, 3, 4
    arr[::2] = -1          # every second element (indices 0, 2, 4, ...)
    return arr.tolist()


def cap_above(values: list[float], limit: float) -> list[float]:
    """Replace all values greater than limit with limit using a single mask."""
    arr = np.asarray(values, dtype=float).copy()
    arr[arr > limit] = limit
    return arr.tolist()


def celsius_to_fahrenheit(values: list[float]) -> list[float]:
    """Convert the whole vector from Celsius to Fahrenheit without a loop."""
    arr = np.asarray(values, dtype=float)
    return (arr * 9 / 5 + 32).tolist()