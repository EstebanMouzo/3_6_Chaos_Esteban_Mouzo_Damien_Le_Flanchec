# 3.6. Disorder in spatially extended systems

This repository contains project 3.6. for the computational physics course PHY51171, done by Esteban Mouzo and Damien Le Flanchec.

## Goals of the project

This project consists in studying the rich physics of transition to disorder for spatially extended
systems. A prototypical amplitude equation describes a large amount of phenomena occurring in unstable
systems, from nonlinear waves to phase transitions, from chemical reactions, superconductivity,
superfluidity, and Bose-Einstein condensates to liquid crystals and strings in field theory. The
goal of this project consists in investigating different regimes described by the complex Ginzburg-
Landau equation in two spatial dimensions, with periodic boundary conditions.

## Repository layout

```
.
├── design/                         exploration and prototyping
│   └── chaos_design_Fourier.ipynb
|   └── chaos_design.ipynb
├── analysis/                       scripts that turn results into figures
│   ├── animations.py
│   └── Benjamin_Feir.py
│   └── plots.py
├── production/                     code that generates the data
│   ├── chaos/                      the simulation library
│   │   ├── crank_nicolson.py       CN solver
│   │   ├── fourier.py              Peudo-spectral solver
│   │   ├── plots.py                ploting functions
|   ├── run.py
├── figures/                        figures included in the report
|   ├── Fourier/                    figures made with the Pseudo-Spectral method
|   ├── Crank_Nicolson/             figures made with the Crank-Nicolson method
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