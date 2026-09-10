PY = .venv/bin/python3
PIP = .venv/bin/pip3

run:
	${PY} pac_man.py game_config.json

maze:
	python3 maze_display.py

install:
	python3 -m venv .venv
	${PIP} install mazegenerator-00001-py3-none-any.whl
	${PIP} install -r requirements.txt

uninstall:
	rm -rf .venv

clean: uninstall
	rm -rf __pycache__
	rm -rf .mypy_cache

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	flake8
	mypy --strict
