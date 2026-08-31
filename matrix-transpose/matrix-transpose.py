import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A=np.array(A) #create a numpy array using the input data
    new_a=np.zeros((A.shape[1],A.shape[0]), dtype=int) #create temp array for the transpose
    for _ in np.arange(A.shape[0]):
        new_a[:,_]=A[_] #assigning every element in row A to column in new_a
    return new_a

