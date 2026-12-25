from .matrix_shape import matrix_shape

def print_matrix(A: list[list[float]]) -> None:
    try:
        shapeA = matrix_shape(A)
    except ValueError as message:
        raise ValueError(f"Invalid: {message}")
    m, n = shapeA
    for i in range(m):

        print("|", end='')
        for j in range(n):
            if j == 0:
                print(f"{A[i][j]}", end='')
            else:
                print(f" {A[i][j]}", end='')
        print("|")
