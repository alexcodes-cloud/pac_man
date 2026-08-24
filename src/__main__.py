import arcade
<<<<<<< HEAD:src/__main__.py
from .game_menu import StartView
from .game_leaderboard import HighScoresView
from .maze_display import MazeWindow
from .game_parser import Parse, ParseError
from .pac_man import PacMan
=======
from game_menu import StartView
from game_leaderboard import HighScoresView
from maze_display import MazeWindow
from game_parser import Parse

>>>>>>> 642e770fb7b874bd4e1e85042735d393d188fb3e:main.py

class main_window(arcade.Window):
    def __init__(self):
        super().__init__(center_window=True)

        self.parsed_data = Parse().parse_config_file("./json_data/game_config.json")
        """
            work with it as a normal dict, everything is good in that parser,
            'till now :)', it will raise an error only in the case of the json
            is not valid in the file or the file is not found so start linking
            the parser data to the views
        """

        print(self.parsed_data)

        self.menu = StartView()
        self.game = None
        self.board = HighScoresView()
        self.pac_man = None

        self.show_view(self.menu)

    def create_new_game(self):
        self.pac_man = PacMan(
            3, 10, 10, 10, 0, 0
        )
        
        self.game = MazeWindow(self.pac_man)
        self.show_view(self.game)


if __name__ == "__main__":
    window = main_window()
    window.run()