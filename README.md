# 3.6. Disorder in spatially extended systems

This repository contains project 3.6. for the computational physics course PHY51171, done by Esteban Mouzo and Damien Le Flanchec.

## Goals of the project

This project consists in studying the rich physics of transition to disorder for spatially extended
systems. A prototypical amplitude equation describes a large amount of phenomena occurring in unstable
systems, from nonlinear waves to phase transitions, from chemical reactions, superconductivity,
superfluidity, and Bose-Einstein condensates to liquid crystals and strings in field theory. The
goal of this project consists in investigating different regimes described by the complex Ginzburg-
Landau equation (CGLE) in two spatial dimensions. A combination of algorithms presented
during the lecture on advection-diffusion equations can be used to build a code solving the
CGLE.

A pseudo-spectral method with an exponential time differencing scheme is well suited, and its
accuracy should be checked first, for instance on the Benjamin-Feir instability of plane waves,
whose growth rate is known analytically. The main goal is then to reconstruct the phase diagram
of Chaté and Manneville: phase turbulence, defect turbulence, frozen states of spirals, and the
transitions between them. These regimes can be characterized quantitatively by the density of
topological defects, the correlation length and the spectrum of Lyapunov exponents, which gives
access to the dimension of the chaotic attractor. Finally, one can look at the dynamics of spiral
waves, which are observed in chemical reactions and in the heart, and at their interactions.

## Repository layout

```
.
├── design/                         exploration and prototyping
│   └── chaos_design_Fourier.ipynb
|   └── chaos_design.ipynb
├── production/                     code that generates the data
│   ├── chaos/                      the simulation library
│   │   ├── crank_nicolson.py       CN solver
│   │   ├── fourier.py              Peudo-spectral solver
│   │   ├── plots.py                ploting functions
├── figures/                        figures included in the report
|   ├── Fourier/
|   ├── Crank_Nicolson/  
├── report/                         LaTeX source of the report
├── tests/                          unit tests (pytest)
└── Makefile                        shortcuts to reproduce everything
```

## Installation

The project uses [uv](https://docs.astral.sh/uv/) to manage Python and the
dependencies:

```bash
uv sync
```

With plain `pip`, create a virtual environment and run `pip install -e .`
followed by `pip install pytest ruff jupyterlab`.

...

## Usage

```bash
make test                   # run the unit tests
make plots                  # run plots
make animations             # run animations (which takes much longer)
make Beloussov_Jabotinski   # run the Beloussov_Jabotinski reaction example
make report                 # compile report/chaos.pdf
```