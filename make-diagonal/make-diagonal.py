import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    array = np.zeros((len(v),len(v)))
    for i in range (0, len(v)):
        array[i][i]= v[i]
    return array
    pass