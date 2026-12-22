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

build:
	uv run pyinstaller \
    --clean \
    --noconfirm \
    --name PacMan \
    --windowed \
    --onedir \
    --add-data "assets:assets" \
    --add-data "characters/images:characters/images" \
    --add-data "game_config.json:." \
    pac-man.py

.PHONY: run install clean lint debug build