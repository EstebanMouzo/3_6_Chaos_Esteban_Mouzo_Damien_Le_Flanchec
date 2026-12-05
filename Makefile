# Reproduce the whole project with `make all`.
# Every command is run inside the project environment managed by uv.

RUN := uv run

.PHONY: all install test lint data figures report clean

all: test data figures report

install:
	uv sync

test:
	$(RUN) pytest

data: results/configurations.npz
	$(RUN) python production/run_simulation.py --sizes 4 8 16 32 64

results/configurations.npz:
	$(RUN) python production/sample_configurations.py

figures:
	$(RUN) python analysis/make_figures.py

report:
	cd report && latexmk -pdf -quiet chaos.tex

clean:
	cd report && latexmk -C chaos.tex
