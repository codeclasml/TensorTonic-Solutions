import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A=np.array(A)
    new_a=np.zeros((A.shape[1],A.shape[0]), dtype=int)
    for _ in np.arange(A.shape[0]):
        new_a[:,_]=A[_]
    return new_a
