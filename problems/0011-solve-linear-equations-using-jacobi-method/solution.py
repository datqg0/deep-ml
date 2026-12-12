import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    D = np.diag(A)
    Q = A-np.diag(D)
    x = np.zeros(len(b))
    for i in range(n):
        x = (b-Q@x)/D 
    return x