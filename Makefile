# Reproduce the whole project with `make all`.
# Every command is run inside the project environment managed by uv.

RUN := uv run

.PHONY: all install test lint data figures report clean

all: test plots animations Beloussov_Jabotinski report

install:
	uv sync

test:
	$(RUN) pytest

plots:
	$(RUN) python production/run_plots.py

animations:
	$(RUN) python production/run_animations.py

Beloussov_Jabotinski:
	$(RUN) python production/run_Beloussov_Jabotinski.py

report:
	cd report && latexmk -pdf -quiet chaos.tex

clean:
	cd report && latexmk -C chaos.tex
