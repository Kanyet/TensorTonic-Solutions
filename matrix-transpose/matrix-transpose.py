import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    result = []
    for i in range(len(A)):
        if result == []:
            result = [[] for _ in range(len(A[i]))]
        else:
            pass
        for j in range(len(A[i])):
            result[j].append(A[i][j])
    return np.array(result)