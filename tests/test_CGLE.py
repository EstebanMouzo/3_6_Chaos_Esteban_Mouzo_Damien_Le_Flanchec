import numpy as np
from production import chaos

def test_nothing():
    assert True

def test_zero_solution_SP():
    SP = chaos.Spectral2D_CGL(0, 100, 32, 10, 1000, 2, -0.7)
    IC = np.zeros((32, 32), dtype=complex)
    solution = SP.solve(IC)
    assert np.all(solution == 0)

def test_zero_solution_CN():
    CN = chaos.CrankNicolson(0, 100, 32, 10, 1000, 2, -0.7)
    IC = np.zeros((32, 32), dtype=complex)
    solution = CN.solve(IC)
    assert np.all(solution == 0)
    