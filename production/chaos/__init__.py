"""Simulation of the Complex Ginzburg-Landau Equation in 2D

The model is defined on an L x L square lattice with periodic boundary

The equation is given by
    dA/dt = A + (1 + i alpha) Laplacian(A) - (1 + i beta) |A|^2 A

* ``fourier``: pseudo-spectral solver,
* ``crank_nicolson``: crank-nicolson solver,
"""

from chaos.crank_nicolson import CrankNicolson
from chaos.fourier import Gaussian2D, Spectral2D_CGL
from chaos.plots import plot_states, plot_statistics, animate_Ginzburg_Landau_2D_X, animate_Ginzburg_Landau_2D_AP, animate_Ginzburg_Landau_2D_ARI

__all__ = [
    "CrankNicolson",
    "Gaussian2D",
    "Spectral2D_CGL",
    "plot_states",
    "plot_statistics",
    "animate_Ginzburg_Landau_2D_X",
    "animate_Ginzburg_Landau_2D_AP",
    "animate_Ginzburg_Landau_2D_ARI",
]
