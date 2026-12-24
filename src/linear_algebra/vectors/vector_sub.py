def vector_sub(u: list[float], v: list[float]) -> list[float]:
    new_vector = []
    nu = len(u)
    nv = len(v)
    if (nu == 0 or nu != nv):
        raise ValueError("Error: Dimensions")
    for i in range(nu):
        new_vector.append(u[i] - v[i])
    return new_vector
