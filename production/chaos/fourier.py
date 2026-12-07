import numpy as np
from collections.abc import Callable

from dataclasses import dataclass

@dataclass
class Gaussian2D:
    """A 2D Gaussian pulse of given width and amplitude, centered at (x0, y0)."""
    width: float
    amplitude: float
    x0: float
    y0: float

    def __call__(self, x: np.ndarray, y: np.ndarray) -> np.ndarray:
        return self.amplitude * np.exp(-(((x - self.x0) / self.width) ** 2 + ((y - self.y0) / self.width) ** 2))

class Spectral2D_CGL:
    """
    Solve the CGLE with Fourier modes.
    du/dt = Lu + Nu where L is linear and N nonlinear
    L = 1 - (1 + i alpha)Δ
    N = (-1 - i beta) |u|^2 u
    """

    def __init__(self, x_min: float, x_max: float, n_points: int, t_max: float, n_t: int, alpha: float, beta: float) -> None:
        self.x_min, self.x_max, self.n_points, self.t_max, self.n_t, self.alpha, self.beta = x_min, x_max, n_points, t_max, n_t, alpha, beta
        self.x, self.dx = np.linspace(x_min, x_max, n_points, endpoint=False, retstep=True)
        self.y, self.dy = np.linspace(x_min, x_max, n_points, endpoint=False, retstep=True)

        self.kx = 2 * np.pi * np.fft.fftfreq(n_points, d=self.dx)
        self.ky = 2 * np.pi * np.fft.fftfreq(n_points, d=self.dy)
        kx2d, ky2d = np.meshgrid(self.kx, self.ky)      # 2D arrays of wave numbers for the Fourier transform
        self.k2 = kx2d**2 + ky2d**2

        self.u = np.zeros((n_points, n_points))
        self.t = 0.0                                    # current time
        self.times = np.linspace(0, t_max, n_t + 1)     # time steps


    def initialize(self, func: Callable[[np.ndarray, np.ndarray], np.ndarray]) -> None:
        """Set the initial condition u(x, y, 0) = func(x, y)."""
        X, Y = np.meshgrid(self.x, self.y)
        self.u = func(X, Y)
        self.t = 0.0

    def step(self, dt: float) -> None:
        """Advance the solution from t to t + dt."""
        # Linear operator in Fourier
        L = 1 - (1 + 1j * self.alpha) * self.k2

        # Nonlinear term in physical space
        N = -(1 + 1j*self.beta) * np.abs(self.u)**2 * self.u
        # Propagator of the nonlinea term
        Q = np.full_like(L, dt)
        mask = (L != 0) # if L == 0, then Q = dt, else Q = (exp(L/dt) - 1)/L
        Q[mask] = np.expm1(L[mask] * dt) / L[mask]

        u_hat = np.fft.fft2(self.u)
        N_hat = np.fft.fft2(N)

        u_hat = u_hat * np.exp(L*dt) + N_hat * Q

        self.u = np.fft.ifft2(u_hat)
        self.t += dt                  # update current time

    def solve(self, initial_condition: np.ndarray, period_of_steps_to_save: int = 1) -> np.ndarray:
        """Solve the CGLE with the given initial condition."""
        self.u = initial_condition.copy()
        self.t = 0.0

        # Save the solution at every period_of_steps_to_save time steps in order to save memory
        self.times = np.arange(0, self.n_t + 1, period_of_steps_to_save) * self.t_max / self.n_t

        solution = np.zeros((len(self.times), *self.u.shape), dtype=np.complex128)
        solution[0] = self.u.copy()
        for n in range(1, self.n_t + 1):
            self.step(self.t_max / self.n_t)
            if n % period_of_steps_to_save == 0:
                solution[n // period_of_steps_to_save] = self.u.copy()
        return solution