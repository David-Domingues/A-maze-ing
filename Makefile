

install:
	pip install uv
	uv python install 3.10

run:
	uv run --python 3.10 test.py

debug:
