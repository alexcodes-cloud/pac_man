run:
	uv run pac-man.py game_config.json

install:
	uv sync

clean:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" \) -prune -exec rm -rf {} +

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude=resourses

debug:
	uv run -m pdb pac-man.py game_config.json

.PHONY: run install clean lint debug