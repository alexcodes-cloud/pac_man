import arcade
from .game_menu import StartView
from .game_leaderboard import HighScoresView
from .maze_display import MazeWindow
from .game_parser import Parse, ParseError
from .pac_man import PacMan

class main_window(arcade.Window):
    def __init__(self):
        super().__init__(center_window=True)

        self.parsed_data = Parse().parse_config_file("./json_data/game_config.json")
        """
            Need Data from parser i think i should get it here
            if it valid or raise an error if something can't skipp it :)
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



def main():
    window = main_window()
    window.run()

if __name__ == "__main__":
    main()
