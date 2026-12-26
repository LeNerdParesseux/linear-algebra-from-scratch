from .is_upper_triangular import is_upper_triangular

def back_substitution(U: list[list[float]], y: list[float]) -> list[float]:
    try:
        shapeA = is_upper_triangular(U)
    except ValueError as message:
        raise ValueError(f"{message}")
    m, n = shapeA
    if n != len(y):
        raise ValueError("Incompatible dimensions")
    compatible_solution = []
    i = m-1
    while (i >= 0):
        v_sum = 0
        for k in range(i+1, n):
            v_sum += (U[i][k] * compatible_solution[k-(i+1)])
        solution = (y[i] - v_sum)/U[i][i]
        compatible_solution = [solution] + compatible_solution
        i -= 1

    return compatible_solution
