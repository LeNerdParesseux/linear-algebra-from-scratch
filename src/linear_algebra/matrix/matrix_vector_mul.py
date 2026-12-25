from .matrix_shape import matrix_shape
from .print_matrix import print_matrix

def matrix_vector_mul(A: list[list[float]], v: list[float]) -> list[float]:
    try: 
        shapeA = matrix_shape(A)
    except ValueError as message:
        raise ValueError(f"Error: {message}")

    m, n = shapeA
    if n != len(v):
        raise ValueError(f"Incompatible dimensions")

    new_matrix = []
    for i in range(m):
        new_coordinate = 0
        for j in range(n):
            new_coordinate += A[i][j] * v[j]
        new_matrix.append(new_coordinate)

    return new_matrix