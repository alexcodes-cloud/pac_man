run: install
	uv run pac_man.py game_config.json

install:
	uv sync

clean:
	find . -type d \( -name "__pycache__" -o -name ".mypy_cache" \) -prune -exec rm -rf {} +

# when we finish we must remove the following exclude from flake and mypy: --exclude=resourses
lint:
	flake8 . --exclude=resourses
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude=resourses

lint-strict:
	flake8 . --exclude=resourses
	mypy --strict --exclude=resourses
