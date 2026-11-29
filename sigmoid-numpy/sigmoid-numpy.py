import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    if isinstance(x,list) :
       output = [1/(1+np.exp(-y)) if isinstance(y,(int, float)) else [1/(1+np.exp(-z)) for z in y] for y in x]
      #output= [1/(1+np.exp(-np.array(y))) for y in x]
    if isinstance(x, (int, float)) :
      output = 1/(1+ np.exp(-x))
    return output
    pass