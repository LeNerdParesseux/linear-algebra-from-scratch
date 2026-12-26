# Linear Algebra From Scratch

## Description of the project

Before I started this project, I had never worked with matrices. During the holidays, I wanted to explore something outside my coursework at EPITA and 42, so I took my first step towards machine learning and deep learning by studying linear algebra on my own.

At 42, I learned how to teach myself unfamiliar concepts by building things from scratch. I applied that approach here to understand the calculations behind operations I would later use in NumPy. For example, I started with the dot product of two vectors and then used the same idea to work out how to multiply two matrices.

I built my first Python package using only the standard library. It supports vector and matrix operations and solves square linear systems with a unique solution. I packaged the code so I could reuse it in future projects and others could import it into theirs.

## Structure

I grouped the functions by topic, with one Python file per function.

```text
linear-algebra-from-scratch/
├── README.md
├── pyproject.toml
├── tester.py
└── src/
    └── linear_algebra/
        ├── __init__.py
        ├── vectors/
        │   ├── __init__.py
        │   ├── vector_add.py
        │   ├── vector_sub.py
        │   ├── scalar_multiply_vector.py
        │   ├── dot.py
        │   ├── norm.py
        │   └── distance.py
        ├── matrix/
        │   ├── __init__.py
        │   ├── matrix_shape.py
        │   ├── matrix_add.py
        │   ├── matrix_scalar_mul.py
        │   ├── identity.py
        │   ├── transpose.py
        │   ├── matrix_vector_mul.py
        │   ├── matrix_multiply.py
        │   └── print_matrix.py
        └── systems/
            ├── __init__.py
            ├── is_upper_triangular.py
            ├── gaussian_elimination.py
            ├── back_substitution.py
            └── solve_linear_system.py
```

### Function reference

#### Vectors

| Function | Operation | Formula |
| --- | --- | --- |
| `vector_add(u, v)` | Add corresponding coordinates | $`(u+v)_i=u_i+v_i`$ |
| `vector_sub(u, v)` | Subtract corresponding coordinates | $`(u-v)_i=u_i-v_i`$ |
| `scalar_multiply_vector(k, v)` | Scale a vector | $`(kv)_i=kv_i`$ |
| `dot(u, v)` | Dot product | $`u\cdot v=\sum_{i=1}^{n}u_iv_i`$ |
| `norm(v)` | Euclidean length | $`\lVert v\rVert_2=\sqrt{\sum_{i=1}^{n}v_i^2}`$ |
| `distance(u, v)` | Euclidean distance | $`d(u,v)=\sqrt{\sum_{i=1}^{n}(u_i-v_i)^2}`$ |

#### Matrices

| Function | Operation | Formula or method |
| --- | --- | --- |
| `matrix_shape(A)` | Check that all rows have the same length | Return `(rows, columns)`. |
| `matrix_add(A, B)` | Add corresponding entries | $`(A+B)_{ij}=a_{ij}+b_{ij}`$ |
| `matrix_scalar_mul(k, A)` | Scale every entry | $`(kA)_{ij}=ka_{ij}`$ |
| `identity(n)` | Build an $`n\times n`$ identity matrix | Put ones on the main diagonal and zeros elsewhere. |
| `transpose(A)` | Exchange rows and columns | $`(A^T)_{ij}=a_{ji}`$ |
| `matrix_vector_mul(A, v)` | Take the dot product of each row with a vector | $`(Av)_i=\sum_{j=1}^{n}a_{ij}v_j`$ |
| `matrix_multiply(A, B)` | Take the dot product of each row of $`A`$ with each column of $`B`$ | $`(AB)_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj}`$ |
| `print_matrix(A)` | Display a matrix | Print one row per line. |

#### Linear systems

| Function | Operation | Formula or method |
| --- | --- | --- |
| `is_upper_triangular(A)` | Check that every entry below the main diagonal is zero | $`a_{ij}=0`$ whenever $`i>j`$ |
| `gaussian_elimination(A, b)` | Reduce the system using partial pivoting | $`[A\mid b]\rightarrow[U\mid y]`$ |
| `back_substitution(U, y)` | Solve from the last row upwards | $`x_i=\frac{y_i-\sum_{j=i+1}^{n}u_{ij}x_j}{u_{ii}}`$ |
| `solve_linear_system(A, b)` | Find the unique solution of $`Ax=b`$ | Apply Gaussian elimination, then back substitution. |

### How the solver works

At each step $`k`$, the solver selects the entry with the largest absolute value in column $`k`$ among rows $`k`$ through $`n`$. It swaps that row with row $`k`$, then clears each entry below the pivot using the following operation on the augmented matrix.

$$
R_i \leftarrow R_i - \frac{a_{ik}}{a_{kk}}R_k, \qquad i>k
$$

Applying the same operations to the right-hand side keeps the system equivalent to the original. Once the matrix is upper triangular, the last equation contains just one unknown. The solver works upwards, substituting the values it has already found.

### Testing

`tester.py` groups tests by function. It uses assertions to check results for valid inputs and an `expect_error` helper to check that invalid inputs raise `ValueError`.

## Skills obtained

This was my first time turning mathematical methods of this complexity into working code.

- **Linear algebra.** I learned how to multiply and transpose matrices, compute determinants by Laplace expansion, and solve systems using Gaussian elimination and back substitution.
- **Algorithm design.** I learned to translate sums into loops and to keep track of row operations. Pivoting helped me understand why a zero on the diagonal can sometimes be fixed by swapping two equations.
- **Python packaging.** I built my first installable library, configured package discovery in `pyproject.toml`, and used `__init__.py` files to simplify imports.
- **Testing.** I learned to check both the numerical result of a calculation and how a function responds to invalid input.

## Usage

### Local installation

From the repository root, run

```bash
python -m pip install .
```

If you plan to edit the source code, use an editable installation instead. Changes to Python files will take effect without reinstalling the package.

```bash
python -m pip install -e .
```

### Vectors

```python
from linear_algebra.vectors import vector_add, dot, norm

u = [3, 4]
v = [1, 2]

print(vector_add(u, v))  # [4, 6]
print(dot(u, v))         # 11
print(norm(u))           # 5.0
```

### Matrices

```python
from linear_algebra.matrix import matrix_multiply, transpose

A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

print(matrix_multiply(A, B))  # [[19, 22], [43, 50]]
print(transpose(A))           # [[1, 3], [2, 4]]
```

### Linear systems

Solve the equations $`2x+y=5`$ and $`x+3y=5`$.

```python
from linear_algebra.systems import solve_linear_system

A = [[2, 1], [1, 3]]
b = [5, 5]

print(solve_linear_system(A, b))  # [2.0, 1.0]
```

### Running tests

From the repository root, run

```bash
python tester.py
```
