import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    x_v = np.asarray(x, dtype=float)
    return 1/(1+np.exp(-x_v))
    pass