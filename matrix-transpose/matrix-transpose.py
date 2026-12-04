import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    n=len(A)
    m=len(A[0])

    B=np.zeros((m,n),dtype=np.array(A).dtype)
    for i in range(n):
        for j in range(m):
            B[j][i]=A[i][j]

    return B
    
    pass
