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