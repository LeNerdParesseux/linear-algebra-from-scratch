from .matrix_shape import matrix_shape

def transpose(A: list[list[float]]) -> list[list[float]]:
    try:
        shapeA = matrix_shape(A)
    except ValueError as message:
        raise ValueError(f"Invalid: {message}")
    
    new_matrix = []
    m, n = shapeA
    for j in range(n):
        new_line = []
        for i in range(m):
            new_line.append(A[i][j])
        new_matrix.append(new_line)
    return new_matrix
