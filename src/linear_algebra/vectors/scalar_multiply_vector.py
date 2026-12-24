def scalar_multiply_vector(k: float, v: list[float]) -> list[float]:
    n = len(v)
    if (n == 0):
        raise ValueError("Error: Dimensions")
    new_vector = []
    for i in range(n):
        new_vector.append(v[i] * k)
    return new_vector