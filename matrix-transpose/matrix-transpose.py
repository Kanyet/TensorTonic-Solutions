import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    # # List
    # result = []
    # for i in range(len(A)):
    #     if result == []:
    #         result = [[] for _ in range(len(A[i]))]
    #     else:
    #         pass
    #     for j in range(len(A[i])):
    #         result[j].append(A[i][j])
    # return np.array(result)

    # Half Numpy
    m,n = len(A), len(A[0])
    result = np.zeros((n,m))

    for i in range(m):
        for j in range(n):
            result[j][i] = A[i][j]
    return result