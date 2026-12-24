from math import sqrt

def distance(u: list[float], v: list[float]) -> float:
    nu = len(u)
    nv = len(v)
    if (nu == 0 or nu != nv):
        raise ValueError("Error: Dimensions")
    
    sum_differences_squared = 0
    for i in range(nu):
        sum_differences_squared += (u[i] - v[i])**2

    euclidean_distance = sqrt(sum_differences_squared)
    return euclidean_distance

