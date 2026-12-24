def matrix_shape(A: list[list[float]]) -> tuple[int, int]:
    m = len(A)
    if m == 0:
        raise ValueError("Error: Empty")
    n = len(A[0])
    for i in range(1, m):
        if len(A[i]) != n:
            raise ValueError("Error: Rows of different lengths")
    return (m, n)