from math import sqrt

def norm(v: list[float]) -> float:
    n = len(v)
    if n == 0:
        raise ValueError("Error: Empty")
    sum_square = 0
    for i in range(n):
        sum_square += v[i] * v[i]
    euclidean_len = sqrt(sum_square)
    return euclidean_len
