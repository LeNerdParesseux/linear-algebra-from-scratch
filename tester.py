from src.linear_algebra.vectors import *
from src.linear_algebra.matrix import *
from src.linear_algebra.systems import *

def expect_error(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError("ValueError expected")

### VECTORS ###
assert vector_add([1, 2], [3, 4]) == [4, 6]
expect_error(vector_add, [1, 2], [3])
print("[OK] vector_add")

assert vector_sub([4, 3], [1, 5]) == [3, -2]
expect_error(vector_sub, [1, 2], [3])
print("[OK] vector_sub")

assert scalar_multiply_vector(3, [1, -2]) == [3, -6]
expect_error(scalar_multiply_vector, 3, [])
print("[OK] scalar_multiply_vector")

assert dot([1, 2], [3, 4]) == 11
expect_error(dot, [1, 2], [3])
expect_error(dot, [], [])
print("[OK] dot")

assert norm([3, 4]) == 5.0
expect_error(norm, [])
print("[OK] norm")

assert distance([0, 0], [3, 4]) == 5.0
expect_error(distance, [], [])
print("[OK] distance")

### MATRIX ###
assert matrix_shape([[1,2,3], [4,5,6], [7,8,9], [10,11,12]]) == (4, 3)
expect_error(matrix_shape, [])
expect_error(matrix_shape, [[1,2,3], [1,2]])
print("[OK] matrix_shape")

assert matrix_add([[1, 2]], [[3, 4]]) == [[4, 6]]
expect_error(matrix_add, [], [])
expect_error(matrix_add, [[1, 2, 3], [4, 5, 6]], [[1, 2], [3, 4], [5, 6]])
print("[OK] matrix_add")

assert matrix_scalar_mul(-3, [[1, 2]]) == [[-3, -6]]
expect_error(matrix_scalar_mul, -3, [[1, 2], [1, 2, 3]])
print("[OK] matrix_scalar_mul")

assert identity(2) == [[1, 0], [0, 1]]
expect_error(identity, -9)
print("[OK] identity")

assert transpose([[1, 2, 3]]) == [[1], [2], [3]]
expect_error(transpose, [])
print("[OK] transpose")

assert matrix_vector_mul([[1, 2], [3, 4]], [1, 1]) == [3, 7]
expect_error(matrix_vector_mul, [[1, 2], [3, 4]], [1,1,1])
print("[OK] matrix_vector_mul")

assert matrix_multiply([[1, 2], [3, 4]], [[2, 0], [1, 2]]) == [[4, 4], [10, 8]]
expect_error(matrix_multiply, [[1, 2], [3, 4]], [[1, 2], [3, 4], [5, 6]])
print("[OK] matrix_multiply")

### SYSTEMS ###
assert is_upper_triangular([[1,2,8,9], [0,4,5,4], [0,0,1,1], [0,0,0,1]]) == (4, 4)
expect_error(is_upper_triangular, [[1,2,8,9], [0,4,5,4], [0,2,1,1], [0,0,0,1]])
expect_error(is_upper_triangular, [[1,2,8,9], [0], [0,2,1,1], [0]])
print("[OK] is_upper_triangular")

assert back_substitution([[2, 1], [0, 4]], [4, 8]) == [1.0, 2.0]
expect_error(back_substitution, [[0, 1], [0, 4]], [4, 8])
print("[OK] back_substitution")

assert gaussian_elimination([[4, 2, 2], [2, 3, 1], [0, 1, 2]], [14, 11, 8]) == ([[4, 2, 2], [0, 2, 0], [0, 0, 2]], [14, 4, 6])
expect_error(gaussian_elimination, [], [])
expect_error(gaussian_elimination, [[0, 1], [0, 2]], [1, 2])
print("[OK] gaussian_elimination")

assert solve_linear_system([[4, 2, 2], [2, 3, 1], [0, 1, 2]], [14, 11, 8]) == [1.0, 2.0, 3.0]
assert solve_linear_system([[0, 2], [4, 2]], [4, 8]) == [1.0, 2.0]
expect_error(solve_linear_system, [], [])
expect_error(solve_linear_system, [[2, 4], [1, 2]], [6, 3])
expect_error(solve_linear_system, [[1, 2], [3, 4]], [5, 6, 7])
expect_error(solve_linear_system, [[1, 2, 3], [4, 5, 6]], [7, 8])
print("[OK] solve_linear_system")

print("****All tests passed****")