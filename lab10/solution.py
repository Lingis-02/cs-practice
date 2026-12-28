import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Create table of shape (rows, columns) filled with numbers 0, 1, 2, ... in order."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
              column_start: int, column_stop: int) -> list[list[float]]:
    """Return rectangular slice of matrix using ordinary slicing."""
    arr = np.asarray(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int,
                      column_start: int, column_stop: int, value: float) -> list[list[float]]:
    """In an independent copy, replace rectangular slice with one value."""
    arr = np.asarray(matrix, dtype=float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

