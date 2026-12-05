import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.image import AxesImage
from pathlib import Path
import matplotlib.ticker as ticker
from IPython.display import HTML

import imageio_ffmpeg
plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()

def to_banded(M: np.ndarray) -> np.ndarray:
    """Tridiagonal matrix M in the format of solve_banded: ab[1 + i - j, j] = M[i, j]."""
    ab = np.zeros((3, len(M)), dtype=M.dtype)
    ab[0, 1:] = np.diag(M, 1)    # superdiagonal
    ab[1] = np.diag(M)           # diagonal
    ab[2, :-1] = np.diag(M, -1)  # subdiagonal
    ab[0,0]=M[-1,0]
    ab[2,-1]=M[0,-1]
    return ab


def product_Toeplitz_tridiagonal(c,u):
    '''Product of the symmetric Toeplitz matrix defined by the column c and the vector u '''
    n=len(u)
    diagonal=c[0]
    secondary=c[1]
    v=np.zeros(n, dtype=complex)
    for i in range(n):
        v[i-1]+=u[i]*secondary
        v[i]+=u[i]*diagonal
        if (i!=n-1):
            v[i+1]+=u[i]*secondary
    v[0]+=u[n-1]*secondary
    return v

def norm(vect,n):
    norm=0
    for i in range(n):
        for j in range(n):
            norm+=abs(vect[i,j])
    return(norm)

class CrankNicolson:
    """Solve du/dt = u + (1+i*alpha) (d^2u/dx^2 + d^2u/dy^2) -(beta - i) u |u|^2 with the Crank-Nicolson scheme."""

    def __init__(self, x_min: float, x_max: float, n_x: int, t_max: float, n_t: int, alpha: float, beta: float) -> None:
        self.x, self.dx = np.linspace(x_min, x_max, n_x, retstep=True)
        self.y, self.dy = np.linspace(x_min, x_max, n_x, retstep=True)
        self.t, self.dt = np.linspace(0, t_max, n_t, retstep=True)
        self.n_x=n_x
        self.alpha = alpha
        self.beta = beta
        self.t_max=t_max
        self.x_min, self.x_max = x_min, x_max


    def matrices(self,  method: str = "dense") -> tuple[np.ndarray, np.ndarray]:
        """The matrices A and B of the scheme, including the boundary conditions."""
        alpha = self.alpha
        beta = self.beta
        dt = self.dt
        n = len(self.x)

        def periodic_tridiagonal(lower, diagonal, upper):
            M=np.diag(np.full(n - 1, lower), -1) + np.diag(np.full(n, diagonal)) + np.diag(np.full(n - 1, upper), 1)
            M[0,n-1]=lower
            M[n-1,0]=upper
            return M

        def Toeplitz_tridiagonal(diagonal, secondary):
            # Returns the column
            c=np.zeros(n, dtype=complex)
            c[0] = diagonal
            c[1] = secondary
            c[-1] = secondary
            return c

        ### A and B update matrices such that:
        ### Au(n+1/2,i)=Bu(n,i)+fu(n)
        ### Au(n+1/2,j)=Bu(n,j)+fu(n)

        match method:
            case "dense":
                A = periodic_tridiagonal(-(1 + 1j * alpha), 2*(1 + 1j * alpha) + 2/dt, -(1 + 1j * alpha))
                B = periodic_tridiagonal((1 + 1j * alpha), -2*(1 + 1j * alpha) + 1/2 + 2/dt, (1 + 1j * alpha))
            case "toeplitz":
                A = Toeplitz_tridiagonal(2*(1 + 1j * alpha) + 2/dt, -(1 + 1j * alpha))
                B = Toeplitz_tridiagonal(-2*(1 + 1j * alpha) + 1/2 + 2/dt, (1 + 1j * alpha))

        return A, B


    def sourceGL(self, u: np.ndarray) -> np.ndarray:
        f_u=-(1 + self.beta*1j)*np.abs(u)**2*u/2
        return f_u



    def solve(self, u_init: np.ndarray, method: str = "toeplitz", second_order: bool = True) -> np.ndarray:

        A, B = self.matrices(method)
        match method:
            case "dense":
                B = sparse.csr_array(B)
                solve = lambda rhs: la.solve(A, rhs)
            case "toeplitz":
                solve = lambda rhs: la.solve_toeplitz((A,A), rhs, check_finite=False)
            case _:
                raise ValueError(f"unknown method {method!r}")


        n_x = self.n_x 
        u = np.asarray(u_init, dtype=np.result_type(A, u_init))
        v = np.asarray(u_init, dtype=np.result_type(A, u_init))
        solution = np.empty((len(self.t), n_x, n_x), dtype=u.dtype)
        solution[0] = u

        for n in range(1, len(self.t)):
            ### ADI, first along the i axis
            for j in range(n_x):
                uj=u[:,j]
                f = self.sourceGL(uj)
                match method:
                    case "dense":
                        uj = solve(B @uj + f)
                    case "toeplitz":
                        Buj = product_Toeplitz_tridiagonal(B,uj)
                        uj = solve(Buj + f)
                solution[n,:,j] = uj
                u[:,j]=uj

            ### ADI, second along the j axis
            for i in range(n_x):
                ui=u[i,:]
                f = self.sourceGL(ui)
                match method:
                    case "dense":
                        ui = solve(B @ui + f)
                    case "toeplitz":
                        Bui = product_Toeplitz_tridiagonal(B,ui)
                        ui = solve(Bui + f)
                solution[n,i,:] = ui
                u[i,:]=ui

        return solution