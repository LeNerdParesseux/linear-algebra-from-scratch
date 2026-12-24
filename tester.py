from src.linear_algebra.vectors import *
from src.linear_algebra.matrix import *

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
#Basic
A = [
    [[], [], []], 
    [[], [], []], 
    [[], [], []], 
    [[], [], []]
    ]
#Empty
B = []
#Different lengths
C = [
    [[], [], []], 
    [[], []]
    ]

assert matrix_shape(A) == (4, 3)
expect_error(matrix_shape, B)
expect_error(matrix_shape, C)
print("[OK] matrix_shape")

assert matrix_add([[1, 2]], [[3, 4]]) == [[4, 6]]
expect_error(matrix_add, [], [])
expect_error(matrix_add, [[1, 2, 3], [4, 5, 6]], [[1, 2], [3, 4], [5, 6]])
print("[OK] matrix_add")

print("All tests passed")