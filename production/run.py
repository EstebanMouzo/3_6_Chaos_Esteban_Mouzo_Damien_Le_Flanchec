"""
Compute numerical solutions of the 2D complex Ginzburg-Landau equation.
The solutions and simulation parameters are saved in the analysis directory.
"""

import chaos
import numpy as np

# the random number generator
rng = np.random.default_rng(seed=2026)

# Define parameters for the simulation
x0, x1 = 0, 100
n_points = 256
dt = 0.05
period_of_steps_to_save = 30

# We use a list of known problems (alpha, beta, t_max, initial condition) that produce interesting patterns for the report.
problems = [(-3.5, -0.44, 150, "rd"),       # Defect turbulence
            (2, -0.7, 300, "unif_pert"),    # Phase turbulence
            (-3.5, 0.45, 200, "rd"),        # Nucleation
            (-0.2712, 0.8846, 150, "rd"),   # Frozen States
            ]

# Pseudo-Spectral method
for i in range(len(problems)):
    alpha, beta, t_max, ic = problems[i]
    n_t = int(t_max / dt)
    SP = chaos.Spectral2D_CGL(x0, x1, n_points, t_max, n_t, alpha, beta)

    shape = (len(SP.x), len(SP.y))
    if ic == "rd":
        IC = (rng.standard_normal(shape) +
            1j * rng.standard_normal(shape)) / np.sqrt(2)
        IC /= np.max(np.abs(IC))
    elif ic == "unif_pert":
        phi = 0.1 * rng.standard_normal(shape)
        IC = np.exp(1j * phi)

    solution = SP.solve(IC, period_of_steps_to_save)

    # Save the solution and simulation parameters
    output = f"analysis/SP_A{alpha}_B{beta}.npz"

    np.savez(output, solution=solution, initial_condition=IC, x=SP.x, y=SP.y, times=SP.times,
             alpha=alpha, beta=beta, x_min=x0, x_max=x1, n_points=n_points, t_max=t_max, n_t=n_t,
             dt=dt, period_of_steps_to_save=period_of_steps_to_save,)

# Crank-Nicolson for the first problem
alpha, beta, t_max, ic = problems[0]
n_t = int(t_max / dt)
CN = chaos.CrankNicolson(x0, x1, n_points, t_max, n_t, alpha, beta)
# Using a random initial condition
Random_IC = (rng.standard_normal((len(CN.x), len(CN.y))) / np.sqrt(2) +
                    1j * rng.standard_normal((len(CN.x), len(CN.y))) / np.sqrt(2))
Random_IC /= np.max(np.abs(Random_IC))

solution = CN.solve(Random_IC, method="toeplitz", period_of_steps_to_save=period_of_steps_to_save)

# Save the solution and simulation parameters
output = f"analysis/CN_A{alpha}_B{beta}.npz"

np.savez(output, solution=solution, initial_condition=Random_IC, x=CN.x, y=CN.y, times=CN.times,
            alpha=alpha, beta=beta, x_min=x0, x_max=x1, n_points=n_points, t_max=t_max, n_t=n_t,
            dt=dt, period_of_steps_to_save=period_of_steps_to_save,)


# Benjamin-Feir instability: quantitative validation of both solvers
# The homogeneous solution A(t) = exp(-i*beta*t) is perturbed by a superposition of small modes.
# The amplitude and phase perturbations are chosen along the unstable eigenvectors of the linearized CGLE.
alpha, beta = 2.0, -1.33
x0, x1 = 0, 100
L = x1 - x0
n_points = 128
t_max = 20
dt = 0.01
n_t = int(t_max / dt)
period_of_steps_to_save = 10

epsilon = 1e-5  # amplitude of the perturbation

# Critical wavenumber and unstable Fourier modes to perturb
k_c = np.sqrt(-2*(1 + alpha*beta)/(1 + alpha**2))
modes = np.arange(1, int(np.ceil(k_c*L/(2*np.pi)))) # arrangement of the modes' numbers until k_c
k = 2*np.pi*modes/L                                 # actual modes

# Analytical growth rates (note that in literature it is noted lambda, but we use sigma because python doesn't like lambda)
sigma = -1 - k**2 + np.sqrt(1 - 2*alpha*beta*k**2 - alpha**2*k**4)

# Random amplitude and phase perturbations around the homogeneous solution
r = epsilon * rng.standard_normal((n_points, n_points))
phi = epsilon * rng.standard_normal((n_points, n_points))
# Perturbed initial condition
IC = (1 + r) * np.exp(1j * phi)

for method, Solver in [("SP", chaos.Spectral2D_CGL), ("CN", chaos.CrankNicolson),]:

    solver = Solver(x0, x1, n_points, t_max, n_t, alpha, beta)
    X, Y = np.meshgrid(solver.x, solver.y)

    # Perturbed homogeneous solution
    BF_IC = (1 + r) * np.exp(1j*phi)

    solution = solver.solve(BF_IC, period_of_steps_to_save=period_of_steps_to_save)

    # Save the solution and simulation parameters
    output = f"analysis/BF_A{'p' if alpha >= 0 else 'm'}{abs(alpha)}_B{'p' if beta >= 0 else 'm'}{abs(beta)}_{method}.npz"

    np.savez(output, solution=solution, initial_condition=BF_IC,
            x=solver.x, y=solver.y, times=solver.times,
            alpha=alpha, beta=beta, x_min=x0, x_max=x1,
            n_points=n_points, t_max=t_max, n_t=n_t,
            dt=dt, period_of_steps_to_save=period_of_steps_to_save,
            k=k, modes=modes, sigma=sigma, k_c=k_c, epsilon=epsilon)