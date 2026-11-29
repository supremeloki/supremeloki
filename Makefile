.PHONY: install test lint cards

install:
	python -m pip install -e .

test:
	python -m pytest -q

lint:
	python -m compileall -q src

cards:
	python -m profile_cards --out out
