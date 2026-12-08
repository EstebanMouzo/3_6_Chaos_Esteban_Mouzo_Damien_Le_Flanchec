'''Compute a custom numerical solution'''

from __future__ import annotations
import argparse
import chaos
import numpy as np

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--alpha", type=float, required=True)
    parser.add_argument("--beta", type=float, required=True)
    parser.add_argument("--t_max", type=float, default=200)
    parser.add_argument("--dt", type=float, default=0.05)
    parser.add_argument("--n_points", type=int, default=256)
    parser.add_argument("--L", type=float, default=100)
    parser.add_argument("--period", type=int, default=30)
    parser.add_argument("--method", choices=["SP", "CN"], default="SP")
    parser.add_argument("--ic", choices=["random", "uniform", "phase"], default="random")
    parser.add_argument("--epsilon", type=float, default=0.1)
    return parser.parse_args()

args = parse_args()
rng = np.random.default_rng(2027)

alpha, beta = args.alpha, args.beta
x0, x1 = 0, args.L
n_points = args.n_points
t_max = args.t_max
dt = args.dt
n_t = int(round(t_max / dt))
dt = t_max / n_t
period_of_steps_to_save = args.period

if args.method == "SP":
    solver = chaos.Spectral2D_CGL(x0, x1, n_points, t_max, n_t, alpha, beta)
else:
    solver = chaos.CrankNicolson(x0, x1, n_points, t_max, n_t, alpha, beta)

# Initial condition
shape = (len(solver.y), len(solver.x))
match args.ic:
    case "random":
        # Random complex field -> the presence of defects
        IC = (rng.standard_normal(shape) +
              1j * rng.standard_normal(shape)) / np.sqrt(2)
        IC /= np.max(np.abs(IC))

    case "uniform":
        # Homogeneous solution with small amplitude and phase perturbations
        IC = 1 + args.epsilon * (rng.standard_normal(shape) + 1j * rng.standard_normal(shape)) / np.sqrt(2)

    case "phase":
        # Homogeneous solution with phase perturbations only.
        # The initial amplitude is equal to one everywhere.
        phi = args.epsilon * rng.standard_normal(shape)
        IC = np.exp(1j * phi)

solution = solver.solve(IC, period_of_steps_to_save=period_of_steps_to_save)

# Save the solution and simulation parameters
output = f"analysis/{args.method}_A{'p' if alpha >= 0 else 'm'}{abs(alpha)}_B{'p' if beta >= 0 else 'm'}{abs(beta)}.npz"
np.savez(output, solution=solution, initial_condition=IC,
            x=solver.x, y=solver.y, times=solver.times,
            alpha=alpha, beta=beta, x_min=x0, x_max=x1,
            n_points=n_points, t_max=t_max, n_t=n_t,
            dt=dt, period_of_steps_to_save=period_of_steps_to_save)
print(f"Saved to {output}")