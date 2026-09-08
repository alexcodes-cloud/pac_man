import arcade
from game_menu import StartView
from game_leaderboard import HighScoresView
from maze_display import MazeView
from game_parser import Parse
from player import PacMan
import sys

class main_window(arcade.Window):
    def __init__(self) -> None:
        super().__init__(center_window=True)

        self.parsed_data = Parse().parse_config_file(
            sys.argv[1]
        )
        print(self.parsed_data)

        self.menu = StartView()
        self.game: None | arcade.View = None
        self.board = HighScoresView()
        self.pac_man = None

        self.show_view(self.menu)

    def create_new_game(self) -> None:
        w = self.parsed_data["levels"][0].get("width")
        h = self.parsed_data["levels"][0].get("height")
        pacgums_num = self.parsed_data["levels"][0].get("pacgums")

        self.pac_man = PacMan(
            3, self.parsed_data["score"]["pacgum"],
            self.parsed_data["score"]["super_pacgum"],
            self.parsed_data["score"]["ghost"],
            (w // 2) - 1, h // 2
        )

        self.game = MazeView(self.pac_man, w, h, pacgums_num)
        self.show_view(self.game)


if __name__ == "__main__":
    window = main_window()
    window.run()
