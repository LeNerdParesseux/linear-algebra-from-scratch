def dot(u: list[float], v: list[float]) -> float:
    nu = len(u)
    nv = len(v)
    if (nu == 0 or nu != nv):
        raise ValueError("Error: Dimensions")
    scalar = 0
    for i in range(nu):
        scalar += u[i]*v[i]
    return scalar