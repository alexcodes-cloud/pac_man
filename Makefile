run:
	python3 -m src
maze:
	python3 maze_display.py

menu:
	python3 game_menu.py

leaderboard:
	python3 game_leaderboard.py


install:
	pip install mazegenerator-00001-py3-none-any.whl
	unzip -l mazegenerator-00001-py3-none-any.whl

clean:
	rm -rf __pycache__
	rm -rf src/__pycache__
	rm -rf .mypy_cache

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	 flake8 src/
	 mypy src/ --strict
