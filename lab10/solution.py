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

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Multiply matrix by vector using @ operator."""
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    """Return matrix product left @ right as list of lists."""
    return (np.asarray(left) @ np.asarray(right)).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    """Transpose matrix: rows become columns."""
    return np.asarray(matrix).T.tolist()



def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Solve square system matrix @ x = vector; round to 6 decimals."""
    x = np.linalg.solve(np.asarray(matrix, dtype=float), np.asarray(vector, dtype=float))
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    """Average the last axis of a tensor (e.g. RGB channels of an image)."""
    arr = np.asarray(tensor, dtype=float)
    return arr.mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    """Euclidean distance between two points; round to 6 decimals."""
    distance = np.linalg.norm(np.asarray(first, dtype=float) - np.asarray(second, dtype=float))
    return float(np.round(distance, 6))