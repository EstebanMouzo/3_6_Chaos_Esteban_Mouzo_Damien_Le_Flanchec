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
│   ├── animations.py               creates animations from simulation
│   └── Benjamin_Feir.py            plots the growth rate analysis from make run
│   └── plots.py                    creates plots from simulation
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

All the necessary figures for the report can be recreated with make all, with the exception of Phase_Analysis_4h.png, which can only be redone in the Fourier notebook. This is beacause this particular figure takes several hours to be completed. (With bad parameters, it can take -- we know this by experience -- more than seventeen hours).

In any case, for simplicity, some figures from our own compilation have been added to the github so that
"make report" can work immediately. The current version of the report can also be found in the corresponding repository. A few nice animations are also added in the figures repository.

```bash
make test                   # run the unit tests
make run                    # computes the simulations needed for the report (20-30 min)
make plots                  # run plots
make animations             # run animations (takes longer than plots)
make Benjamin-Feir          # run the Benjamin-Feir analysis from run
make report                 # compile report/chaos.pdf
make custom                 # computes a custom simulation
```

To generate the report, simply execute "make all".

To create a custom simulation, use for example:
```bash
uv run python production/custom.py --alpha 2 --beta -0.7 --t_max 300 --dt 0.02 --n_points 256 --L 100 --method SP --ic random
```