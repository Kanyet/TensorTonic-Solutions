import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a_arr, b_arr = np.array(a), np.array(b)
    num = np.dot(a_arr, b_arr)
    den = np.linalg.norm(a_arr) * np.linalg.norm(b_arr)
    return 0 if den == 0 else num/den
    