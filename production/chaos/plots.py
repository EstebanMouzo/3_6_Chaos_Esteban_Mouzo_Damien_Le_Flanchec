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

from chaos.fourier import Spectral2D_CGL

def plot_states(solution, solver, last_seconds=20, number_of_states=3):
    '''
    Select number_of_states times in the last seconds to plot the amplitude and phase
    '''
    times = solver.times
    times_to_plot = np.linspace(max(times[0], times[-1] - last_seconds), times[-1], number_of_states)
    indices = [np.argmin(np.abs(times - t)) for t in times_to_plot]

    fig, axes = plt.subplots(2, number_of_states, figsize=(5*number_of_states, 10))
    vmax = max(np.abs(solution[i]).max() for i in indices)

    for j, i in enumerate(indices):
        # Amplitude
        im_amp = axes[0, j].imshow(np.abs(solution[i]), cmap="viridis",
                                   vmin=0, vmax=vmax, origin="lower")
        axes[0, j].set_title(f"Amplitude, t = {times[i]}")
        # Phase
        im_phase = axes[1, j].imshow(np.angle(solution[i]), cmap="twilight",
                                     vmin=-np.pi, vmax=np.pi, origin="lower")
        axes[1, j].set_title(f"Phase, t = {times[i]}")

    fig.colorbar(im_amp, ax=axes[0, :], label="Amplitude")
    fig.colorbar(im_phase, ax=axes[1, :], label="Phase")
    fig.savefig((f"figures/{'Fourier' if isinstance(solver, Spectral2D_CGL) else 'Crank_Nicolson'}"
                  f"/states_A{'p' if solver.alpha >= 0 else 'm'}{abs(solver.alpha)}_B{'p' if solver.beta >= 0 else 'm'}{abs(solver.beta)}.png"))

def plot_statistics(solution, t_max):
    '''Plots information on phase and amplitude during the simulation.'''
    amplitude = np.abs(solution)
    phase = np.arctan2(np.imag(solution), np.real(solution))

    mean_amplitude = np.mean(amplitude, axis=(1, 2))
    std_amplitude = np.std(amplitude, axis=(1, 2))
    min_amplitude = np.min(amplitude, axis=(1, 2))
    max_amplitude = np.max(amplitude, axis=(1, 2))

    mean_phase = np.mean(phase, axis=(1, 2))
    std_phase = np.std(phase, axis=(1, 2))
    min_phase = np.min(phase, axis=(1, 2))
    max_phase = np.max(phase, axis=(1, 2))

    fig, axes = plt.subplots(2, 1, figsize=(10, 10))

    times = np.linspace(0, t_max, len(amplitude))

    axes[0].plot(times, mean_amplitude, label="Mean amplitude")
    axes[0].plot(times, std_amplitude, label="Standard deviation")
    axes[0].plot(times, min_amplitude, label="Minimum amplitude", linestyle = "--")
    axes[0].plot(times, max_amplitude, label="Maximum amplitude", linestyle = "--")

    axes[1].plot(times, mean_phase, label="Mean phase")
    axes[1].plot(times, std_phase, label="Standard deviation")
    axes[1].plot(times, min_phase, label="Minimum phase", linestyle = "--")
    axes[1].plot(times, max_phase, label="Maximum phase", linestyle = "--")

    axes[0].set_xlabel("Time")
    axes[0].set_ylabel("Amplitude")
    axes[0].legend()
    axes[0].grid()

    axes[1].set_xlabel("Time")
    axes[1].set_ylabel("Phase")
    axes[1].legend()
    axes[1].grid()

    plt.savefig("../figures/statistics.png")

# Custom formatter function for the phase colorbar
def format_radians(val, pos):
    # Find the multiple of pi/2
    n = int(np.round(val / (np.pi / 2)))
    if n == 0:
        return "0"
    elif n == 1:
        return r"$\frac{\pi}{2}$"
    elif n == -1:
        return r"$-\frac{\pi}{2}$"
    elif n == 2:
        return r"$\pi$"
    elif n == -2:
        return r"$-\pi$"
    elif n % 2 == 0:
        return rf"${n // 2}\pi$"
    else:
        return rf"$\frac{{{n}\pi}}{{2}}$"

def animate_Ginzburg_Landau_2D_X(X: str, solver: Spectral2D_CGL, solution: np.ndarray) -> None:
    """Animate the X characteristic of the 2D field and save as mp4."""
    extent = (solver.x_min, solver.x_max, solver.x_min, solver.x_max)

    fig, ax = plt.subplots(figsize=(5, 4), constrained_layout=True)
    

    if X == "A" or X == None:
        amp_max = float(np.max(np.abs(solution)))
        image = ax.imshow(np.abs(solution[0]), origin="lower", aspect="equal",
                               cmap="viridis", extent=extent, vmin=0, vmax=amp_max)
    elif X == "P":
        image = ax.imshow(np.arctan2(np.imag(solution[0]), np.real(solution[0])), origin="lower", aspect="equal",
                                cmap="twilight", extent=extent,
                                vmin=-np.pi, vmax=np.pi)
    elif X == "R":
        sign_max = float(max(np.max(np.abs(np.real(solution))),
                         np.max(np.abs(np.imag(solution)))))
        image = ax.imshow(np.real(solution[0]), origin="lower", aspect="equal",
                                cmap="viridis", extent=extent,
                                vmin=-sign_max, vmax=sign_max)
    elif X == "I":
        sign_max = float(max(np.max(np.abs(np.real(solution))),
                         np.max(np.abs(np.imag(solution)))))
        image = ax.imshow(np.imag(solution[0]), origin="lower", aspect="equal",
                                cmap="viridis", extent=extent,
                                vmin=-sign_max, vmax=sign_max)

    ax.set(title=X, xlabel="$x$", ylabel="$y$")
    ax.grid(False)
    if X == "P":
        fig.colorbar(image, ax=ax,  ticks=ticker.MultipleLocator(base=np.pi/2),
                 format=ticker.FuncFormatter(format_radians), label="Phase (rad)", pad=0.02)
    else:
        fig.colorbar(image, ax=ax, label=X, pad=0.02)

    def update(frame: int):
        if X == "A" or X == None: image.set_array(np.abs(solution[frame]))
        elif X == "P": image.set_array(np.arctan2(np.imag(solution[frame]), np.real(solution[frame])))
        elif X == "R": image.set_array(np.real(solution[frame]))
        elif X == "I": image.set_array(np.imag(solution[frame]))

        fig.suptitle(f"Ginzburg-Landau evolution of " + X +
                     f"_A{'p' if (np.sign(solver.alpha)==1) else 'm'}{np.abs(solver.alpha)}"+
                     f"_B{'p' if (np.sign(solver.beta)==1) else 'm'}{np.abs(solver.beta)} at t = {solver.times[frame]:.2f}")
        return image

    anim = animation.FuncAnimation(fig, update, frames=len(solver.times), interval=50, blit=False)
    # Save the animation as an mp4 file
    output = Path(f"figures/{'Fourier' if isinstance(solver, Spectral2D_CGL) else 'Crank_Nicolson'}"
                f"/"+X+f"_A{'p' if (np.sign(solver.alpha)==1) else 'm'}{np.abs(solver.alpha)}_B{'p' if (np.sign(solver.beta)==1) else 'm'}{np.abs(solver.beta)}.mp4")
    output.parent.mkdir(parents=True, exist_ok=True)
    anim.save(output, writer=animation.FFMpegWriter(fps=30, extra_args=["-pix_fmt", "yuv420p"]), dpi=200)
    print("Saved the " + X + f" animation to {output}")
    plt.close(fig)

def animate_Ginzburg_Landau_2D_AP(solver: Spectral2D_CGL, solution: np.ndarray) -> HTML:
    """Animate amplitude and phase of the 2D field."""
    extent = (solver.x_min, solver.x_max, solver.x_min, solver.x_max)
    amp_max = float(np.max(np.abs(solution)))

    fig, axes = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)

    amp_image = axes[0].imshow(np.abs(solution[0]), origin="lower", aspect="equal",
                               cmap="viridis", extent=extent, vmin=0, vmax=amp_max)
    phase_image = axes[1].imshow(np.arctan2(np.imag(solution[0]), np.real(solution[0])), origin="lower", aspect="equal",
                                cmap="twilight", extent=extent,
                                vmin=-np.pi, vmax=np.pi)

    axes[0].set(title="Amplitude", xlabel="$x$", ylabel="$y$")
    axes[1].set(title="Phase", xlabel="$x$", ylabel="$y$")
    axes[0].grid(False)
    axes[1].grid(False)
    fig.colorbar(amp_image, ax=axes[0], label="Amplitude", pad=0.02)
    fig.colorbar(phase_image, ax=axes[1],  ticks=ticker.MultipleLocator(base=np.pi/2),
                 format=ticker.FuncFormatter(format_radians), label="Phase (rad)", pad=0.02)

    def update(frame: int):
        amp_image.set_array(np.abs(solution[frame]))
        phase_image.set_array(np.arctan2(np.imag(solution[frame]), np.real(solution[frame])))
        fig.suptitle(f"Ginzburg-Landau evolution of " +
                     f"AP_A{'p' if (np.sign(solver.alpha)==1) else 'm'}{solver.alpha}"+
                     f"_B{'p' if (np.sign(solver.beta)==1) else 'm'}{np.abs(solver.beta)} at t = {solver.times[frame]:.2f}")
        return amp_image, phase_image

    anim = animation.FuncAnimation(fig, update, frames=len(solver.times), interval=50, blit=False)
    # save the animation in a mp4 file:
    output = Path(f"figures/{'Fourier' if isinstance(solver, Spectral2D_CGL) else 'Crank_Nicolson'}"
                f"/"+f"AP_A{'p' if (np.sign(solver.alpha)==1) else 'm'}{np.abs(solver.alpha)}_B{'p' if (np.sign(solver.beta)==1) else 'm'}{np.abs(solver.beta)}.mp4")
    output.parent.mkdir(parents=True, exist_ok=True)
    anim.save(output, writer=animation.FFMpegWriter(fps=30, extra_args=["-pix_fmt", "yuv420p"]), dpi=200)
    print(f"Saved the AP animation to {output}")
    plt.close(fig)

### Animate the amplitude, real part and imaginary part simultaneously

def animate_Ginzburg_Landau_2D_ARI(solver: Spectral2D_CGL, solution: np.ndarray) -> HTML:
    """Animate amplitude, real part, and imaginary part of the 2D field."""
    extent = (solver.x_min, solver.x_max, solver.x_min, solver.x_max)
    amp_max = float(np.max(np.abs(solution)))
    sign_max = float(max(np.max(np.abs(np.real(solution))),
                         np.max(np.abs(np.imag(solution)))))

    fig, axes = plt.subplots(1, 3, figsize=(15, 4), constrained_layout=True)

    amp_image = axes[0].imshow(np.abs(solution[0]), origin="lower", aspect="equal",
                               cmap="viridis", extent=extent, vmin=0, vmax=amp_max)
    real_image = axes[1].imshow(np.real(solution[0]), origin="lower", aspect="equal",
                                cmap="viridis", extent=extent,
                                vmin=-sign_max, vmax=sign_max)
    imag_image = axes[2].imshow(np.imag(solution[0]), origin="lower", aspect="equal",
                                cmap="viridis", extent=extent,
                                vmin=-sign_max, vmax=sign_max)

    axes[0].set(title="Amplitude", xlabel="$x$", ylabel="$y$")
    axes[1].set(title="Real part", xlabel="$x$", ylabel="$y$")
    axes[2].set(title="Imaginary part", xlabel="$x$", ylabel="$y$")
    axes[0].grid(False)
    axes[1].grid(False)
    axes[2].grid(False)
    fig.colorbar(amp_image, ax=axes[0], label="Amplitude", pad=0.02)
    fig.colorbar(real_image, ax=axes[1], label="Real", pad=0.02)
    fig.colorbar(imag_image, ax=axes[2], label="Imaginary", pad=0.02)

    def update(frame: int):
        amp_image.set_array(np.abs(solution[frame]))
        real_image.set_array(np.real(solution[frame]))
        imag_image.set_array(np.imag(solution[frame]))
        fig.suptitle(f"Ginzburg-Landau evolution of " +
                     f"ARI_A{'p' if (np.sign(solver.alpha)==1) else 'm'}{solver.alpha}"+
                     f"_B{'p' if (np.sign(solver.beta)==1) else 'm'}{np.abs(solver.beta)} at t = {solver.times[frame]:.2f}")
        return amp_image, real_image, imag_image

    anim = animation.FuncAnimation(fig, update, frames=len(solver.times), interval=50, blit=False)
    # save the animation in a mp4 file:
    output = Path(f"figures/{'Fourier' if isinstance(solver, Spectral2D_CGL) else 'Crank_Nicolson'}"
                f"/"+f"ARI_A{'p' if (np.sign(solver.alpha)==1) else 'm'}{np.abs(solver.alpha)}_B{'p' if (np.sign(solver.beta)==1) else 'm'}{np.abs(solver.beta)}.mp4")
    output.parent.mkdir(parents=True, exist_ok=True)
    anim.save(output, writer=animation.FFMpegWriter(fps=30, extra_args=["-pix_fmt", "yuv420p"]), dpi=200)
    print(f"Saved the ARI animation to {output}")
    plt.close(fig)