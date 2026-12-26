from src.linear_algebra.matrix.matrix_shape import matrix_shape

def is_upper_triangular(U: list[list[float]]) -> list[float]:
    try:
        shapeA = matrix_shape(U)
    except ValueError as message:
        raise ValueError(f"{message}")

    m, n = shapeA
    for i in range(m):
        for j in range(i):
            if U[i][j] != 0:
                raise ValueError(f"Matrix is not upper triangular")
        if U[i][i] == 0:
            raise ValueError(f"A pivot is zero")
    return shapeA
    