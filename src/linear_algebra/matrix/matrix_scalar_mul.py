from .matrix_shape import matrix_shape

def matrix_scalar_mul(k: float, A: list[list[float]]) -> list[list[float]]:
    try :
        shapeA = matrix_shape(A)
    except ValueError as message:
        raise ValueError(f"Invalid: {message}")
    
    m, n = shapeA
    new_matrix = []
    for i in range(m):
        new_line = []
        for j in range(n):
            new_line.append(k * A[i][j])
        new_matrix.append(new_line)
    return new_matrix

