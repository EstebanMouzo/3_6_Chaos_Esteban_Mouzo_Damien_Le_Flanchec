"""
Produce figures from previously computed solutions of the
2D complex Ginzburg-Landau equation.

The solutions are loaded from the analysis directory.
The figures are saved in the figures directory.
"""

from production import chaos
import numpy as np
from pathlib import Path

# Spectral method
for path in sorted(Path("analysis").glob("SP_*.npz")):

    with np.load(path) as data:

        solution = data["solution"]
        alpha = float(data["alpha"])
        beta = float(data["beta"])
        x0 = float(data["x_min"])
        x1 = float(data["x_max"])
        n_points = int(data["n_points"])
        t_max = float(data["t_max"])
        n_t = int(data["n_t"])

        SP = chaos.Spectral2D_CGL(x0, x1, n_points, t_max, n_t, alpha, beta)
        SP.times = data["times"]

    chaos.plot_states(solution, SP, last_seconds=100, number_of_states=5)


# Crank-Nicolson method
for path in sorted(Path("analysis").glob("CN_*.npz")):

    with np.load(path) as data:

        solution = data["solution"]
        alpha = float(data["alpha"])
        beta = float(data["beta"])
        x0 = float(data["x_min"])
        x1 = float(data["x_max"])
        n_points = int(data["n_points"])
        t_max = float(data["t_max"])
        n_t = int(data["n_t"])

        CN = chaos.CrankNicolson(x0, x1, n_points, t_max, n_t, alpha, beta)
        CN.times = data["times"]

    chaos.plot_states(solution, CN, last_seconds=100, number_of_states=5)