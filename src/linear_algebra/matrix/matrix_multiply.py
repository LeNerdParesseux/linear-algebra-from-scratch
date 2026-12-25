from .matrix_shape import matrix_shape
from .print_matrix import print_matrix

def matrix_multiply(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    try:
        shapeA = matrix_shape(A)
        shapeB = matrix_shape(B)
    except ValueError as message:
        print(f"Invalid: {message}")

    if (shapeA != shapeB):
        raise ValueError("Error: Dimensions differ.")
    
    m, n = shapeA
    n, p = shapeB
    new_matrix = []
    for i in range(m):
        new_line = []
        for j in range(p):
            new_coordinate = 0
            for k in range(n):
                new_coordinate += A[i][k] * B[k][j]
            new_line.append(new_coordinate)
        new_matrix.append(new_line)
    return new_matrix
