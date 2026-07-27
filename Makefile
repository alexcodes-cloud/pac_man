run:
	python3 main.py

maze:
	python3 maze_display.py

# ADD This two if you want to run them speratly (see how in the maze file cs there a views now ;) .)
menu:
	python3 game_menu.py

leaderboard:
	python3 game_leaderboard.py


install:
	pip install mazegenerator-00001-py3-none-any.whl
	unzip -l mazegenerator-00001-py3-none-any.whl