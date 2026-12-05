"""Simulation of the Complex Ginzburg-Landau Equation in 2D

The model is defined on an L x L square lattice with periodic boundary

The equation is given by
    dA/dt = A + (1 + i alpha) Laplacian(A) - (1 + i beta) |A|^2 A

* ``fourier``: pseudo-spectral solver,
* ``crank_nicolson``: crank-nicolson solver,
"""

from chaos.crank_nicolson import Gaussian2D
from chaos.fourier import CrankNicolson

__all__ = [
    "Gaussian2D",
    "CrankNicolson",
]
