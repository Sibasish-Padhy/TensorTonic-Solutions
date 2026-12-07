import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x= np.array(x)
    mean = np.mean(x)
    n = len(x)
    squared_terms= np.dot((x - mean), (x - mean))
    #print(squared_terms)
    sample_variance = (1/(n-1))*squared_terms
    standard_deviation = np.sqrt(sample_variance)
    dict={}
    dict["variance"]=sample_variance
    dict["standard_deviation"]= standard_deviation
    return dict
    #pass