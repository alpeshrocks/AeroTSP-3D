import numpy as np
from aerotsp.geometry.distance import distance_matrix_3d
def test_symmetry():
    coords = [(0,0,0),(1,0,0),(0,1,0)]
    D = distance_matrix_3d(coords)
    assert np.allclose(D, D.T)
def test_diag_zero():
    coords = [(0,0,0),(1,1,1)]
    D = distance_matrix_3d(coords)
    assert np.allclose(np.diag(D), 0)
