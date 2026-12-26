from src.linear_algebra.matrix.matrix_shape import matrix_shape

def absolute_value(x):
    if x < 0:
        return -x
    return x

def gaussian_elimination(A: list[list[float]], b: list[float]) -> tuple[list[list[float]], list[float]]:
    try:
        shapeA = matrix_shape(A)
    except ValueError as message:
        raise ValueError(f"{message}")
    m, n = shapeA
    if n != len(b):
        raise ValueError("Incompatible dimensions")

    U = []
    y = []
    for i in range(m):
        new_line = []
        for j in range(n):
            new_line.append(A[i][j])
        U.append(new_line)
        y.append(b[i])

    for j in range(n):
        maxi = j
        for i in range(j+1, m):
            if absolute_value(U[maxi][j]) < absolute_value(U[i][j]):
                maxi = i
        if U[maxi][j] == 0 or abs(U[maxi][j]) < 1e-12:
            raise ValueError("Matrix is singular")

        U[j], U[maxi] = U[maxi], U[j]
        y[j], y[maxi] = y[maxi], y[j]

        for i in range(j+1, m):
            mulitplicator = U[i][j]/U[j][j]

            for k in range(n):
                U[i][k] = U[i][k] - mulitplicator * U[j][k]

            y[i] = y[i] - mulitplicator * y[j]

    return U, y