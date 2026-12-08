# Reproduce the whole project with `make all`.
# Every command is run inside the project environment managed by uv.

RUN := uv run

.PHONY: install clean all test run Benjamin_Feir plots animations report custom

all: test run Benjamin_Feir plots animations report

install:
	uv sync

test:
	$(RUN) pytest

run:
	$(RUN) python production/run.py

custom:
	$(RUN) python production/custom.py $(ARGS)

plots:
	$(RUN) python analysis/plots.py

animations:
	$(RUN) python analysis/animations.py

Benjamin_Feir:
	$(RUN) python analysis/Benjamin_Feir.py

report:
	cd report && latexmk -pdf -quiet chaos.tex

clean:
	cd report && latexmk -C chaos.tex
