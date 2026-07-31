import arcade
from game_menu import StartView
from game_leaderboard import HighScoresView
from maze_display import MazeWindow
from game_parser import Parse


class main_window(arcade.Window):
    def __init__(self):
        super().__init__(center_window=True)

        self.parsed_data = Parse()
        """
            work with it as a normal dict, everything is good in that parser,
            'till now :)', it will raise an error only in the case of the json
            is not valid in the file or the file is not found so start linking
            the parser data to the views
        """

        self.menu = StartView()
        self.game = None
        self.board = HighScoresView()

        self.show_view(self.menu)

    def create_new_game(self):
        self.game = MazeWindow()
        self.show_view(self.game)


def main():
    window = main_window()
    window.run()


if __name__ == "__main__":
    main()
