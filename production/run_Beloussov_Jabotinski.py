
import chaos
import numpy as np

# the random number generator
rng = np.random.default_rng(seed=2026)

'''This python file gives the example of the Belooussov-Jabotinski reaction, a classic example of non-equilibrium dynamics.'''

# Define parameters for the simulation
x0, x1 = 0, 100
n_points = 256
dt = 0.2

# We use a list of known parameters (alpha, beta) that produce interesting patterns for the report.
alpha_beta = [
                (-3.5, -0.44),       # Default turbulence
                (-3.5, 0.45),        # Nucleation
                (1, -1),             # Default turbulence
             ]

t_max = [
         300,
         300,
         300,
        ]

n_t = [int(t / dt) for t in t_max]

for i in range(len(alpha_beta)):
    alpha, beta = alpha_beta[i]
    SP = chaos.Spectral2D_CGL(x0, x1, n_points, t_max[i], n_t[i], alpha, beta)

    # Using a random initial condition
    Random_IC = (rng.standard_normal((len(SP.x), len(SP.y))) / np.sqrt(2) +
                        1j * rng.standard_normal((len(SP.x), len(SP.y))) / np.sqrt(2))
    Random_IC /= np.max(np.abs(Random_IC))

    period_of_steps_to_save = 30

    solution = SP.solve(Random_IC, period_of_steps_to_save)

    chaos.plot_states(solution, SP, last_seconds=100, number_of_states=5)
    # ani_GL_mp4 = chaos.animate_Ginzburg_Landau_2D_AP(SP, solution)

# for i in range(len(alpha_beta)):
#     alpha, beta = alpha_beta[i]
#     CN = chaos.CrankNicolson(x0, x1, n_points, t_max[i], n_t[i], alpha, beta)
#     # Using a random initial condition
#     Random_IC = (rng.standard_normal((len(SP.x), len(SP.y))) / np.sqrt(2) +
#                         1j * rng.standard_normal((len(SP.x), len(SP.y))) / np.sqrt(2))
#     Random_IC /= np.max(np.abs(Random_IC))

#     period_of_steps_to_save = 10

#     solution = CN.solve(Random_IC, period_of_steps_to_save)

#     chaos.plot_states(solution, CN, last_seconds=20, number_of_states=3)
#     ani_GL_mp4 = chaos.animate_Ginzburg_Landau_2D_AP(CN, solution)