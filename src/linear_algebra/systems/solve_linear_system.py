from .gaussian_elimination import gaussian_elimination
from .back_substitution import back_substitution

def solve_linear_system(A: list[list[float]], b: list[float]) -> list[float]:
    try:
        U, y = gaussian_elimination(A, b)
    except ValueError as message:
        raise ValueError(f"Error Gaussian Elimination: {message}")
    try:
        x = back_substitution(U, y) 
    except ValueError as message:
        raise ValueError(f"Error Back Substitution: {message}")

    return x