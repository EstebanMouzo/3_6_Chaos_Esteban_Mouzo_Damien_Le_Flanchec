# Reproduce the whole project with `make all`.
# Every command is run inside the project environment managed by uv.

RUN := uv run

.PHONY: all install test lint data figures report clean

all: test run report

install:
	uv sync

test:
	$(RUN) pytest

run:
	$(RUN) python production/run.py

report:
	cd report && latexmk -pdf -quiet chaos.tex

clean:
	cd report && latexmk -C chaos.tex
