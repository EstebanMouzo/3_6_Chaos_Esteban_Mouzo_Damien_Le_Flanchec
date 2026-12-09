'''
Measure the growth rates of the Benjamin-Feir instability and compare the spectral and Crank-Nicolson methods
with the analytical relation.

A homogeneous solution of the CGLE is perturbed as an initial condition.
For both SP and CN:
    - Load the simulation.
    - Extract the phase perturbation and its Fourier modes.
    - Measure the growth rate of each mode by linear regression
       of the logarithm of its amplitude over time.
    - Compare the measured growth rates with the analytical
       dispersion relation.
The agreement between numerical and analytical growth rates
provides a quantitative test of the accuracy of both solvers.
'''

import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(7, 5))

for method in ["SP", "CN"]:

    with np.load(f"analysis/BF_Ap2.0_Bm1.33_{method}.npz") as data:
        solution = data["solution"]
        times = data["times"]
        alpha = float(data["alpha"])
        beta = float(data["beta"])
        n_points = int(data["n_points"])
        L = float(data["x_max"] - data["x_min"])
        k_c = float(data["k_c"])

    # The homogeneous solution A_0(t) = exp(-i*beta*t) rotates uniformly
    # in phase. Multiplying the numerical solution by exp(i*beta*t)
    # removes this analytical rotation, leaving only the amplitude
    # and phase perturbations.
    # Taking the argument of the resulting complex field gives the
    # phase perturbation phi(x, y, t).
    phase = np.angle(solution * np.exp(1j * beta * times[:, None, None])) 

    # Compute the 2D Fourier wavevectors
    k = 2 * np.pi * np.fft.fftfreq(n_points, d=L/n_points)
    kx, ky = np.meshgrid(k, k)
    K = np.sqrt(kx**2 + ky**2)

    # Select the unstable Fourier modes
    mask = (K > 0) & (K < k_c)

    # Apply the 2D Fourier transform to the phase perturbation
    phase_hat = np.fft.fft2(phase, axes=(-2, -1)) / n_points**2

    # Extract the amplitude of each unstable Fourier mode
    mode_amplitudes = np.abs(phase_hat[:, mask])
    k = K[mask]

    # Taking the logarithm gives a linear function of time whose slope is the growth rate.
    # Measure the growth rates by linear regression:
    fit = (times >= 5) & (times <= 15) # those times are arbitrary
    rates = np.polyfit(times[fit], np.log(mode_amplitudes[fit]), 1)[0]
    ax.scatter(k, rates, marker="x", label=method)

# Analytical dispersion relation
k_theory = np.linspace(0, 0.9, 500)
sigma_theory = np.real(-1 - k_theory**2 + np.lib.scimath.sqrt(1 - 2*alpha*beta*k_theory**2
                                                              - alpha**2*k_theory**4))

ax.plot(k_theory, sigma_theory, color="r",
        label="Analytical dispersion relation")
ax.set(xlabel=r"Wavenumber k", ylabel=r"Growth rate",
       title="Benjamin-Feir instability", xlim=(0, 0.9), ylim=(-0.15, 0.25))

ax.legend()
plt.tight_layout()
plt.savefig("figures/Benjamin_Feir.png")
plt.close()