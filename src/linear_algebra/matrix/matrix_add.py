from .matrix_shape import matrix_shape

def matrix_add(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    try:
        shapeA = matrix_shape(A)
        shapeB = matrix_shape(B)
    except ValueError as message:
        raise ValueError(f"Invalid Matrix: {message}")
    
    if (shapeA != shapeB):
        raise ValueError("Different dimensions")
    
    new_matrix = []
    rows = shapeA[0]
    cols = shapeA[1]
    for i in range(rows):
        new_line = []
        for j in range(cols):
            new_line.append(A[i][j] + B[i][j])
        new_matrix.append(new_line)
    return new_matrix
