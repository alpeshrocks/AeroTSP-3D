import numpy as np
def distance_matrix_3d(coords):
    C = np.asarray(coords, dtype=float)
    diff = C[:, None, :] - C[None, :, :]
    D = np.sqrt((diff**2).sum(axis=2))
    return D
