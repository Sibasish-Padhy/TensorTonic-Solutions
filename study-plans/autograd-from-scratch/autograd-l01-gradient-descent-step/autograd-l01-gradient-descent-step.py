import numpy as np

def gradient_descent_step(values: list, gradients: list, learning_rate: float) -> tuple[list, float]:
    """
    Returns a fresh list of updated values and the predicted objective change.
    """
    if values != [] and  gradients !=[]:
         weight_updated = np.array(values) - learning_rate*(np.array(gradients))
         local_prediction = np.dot(np.array(gradients),(weight_updated - np.array(values)))
         return (list(weight_updated), local_prediction)
    else:
        return ([],0.0)
    
    pass
