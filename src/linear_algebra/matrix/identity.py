def identity(n: int) -> list[list[float]]:
    if n <= 0:
        raise ValueError("Error: n is negative or null")

    identity_matrix = []
    for i in range(n):
        new_line = []
        for j in range(n):
            if i == j:
                new_line.append(1)
            else:
                new_line.append(0)
        identity_matrix.append(new_line)
    
    return identity_matrix