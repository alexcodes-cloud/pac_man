run: install
	uv run pac_man.py game_config.json

install:
	uv sync

clean:
	rm -rf __pycache__ .mypy_cache Views/__pycache__ Views/.mypy_cache helpers/__pycache__ helpers/.mypy_cache

# when we finish we must remove the following exclude from flake and mypy: --exclude=resourses
lint:
	flake8 . --exclude=resourses
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs --exclude=resourses

lint-strict:
	flake8 . --exclude=resourses
	mypy --strict --exclude=resourses
