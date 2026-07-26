import arcade
from game_menu import StartView

CELL_SIZE = 32
WIDTH = 20 * CELL_SIZE
HEIGHT = 20 * CELL_SIZE

class main_window(arcade.Window):
    pass


def main():
    window = arcade.Window(WIDTH, HEIGHT, "Maze", resizable=True)
    window.background_color = arcade.color.BLACK
    window.show_view(StartView())
    window.run()


if __name__ == "__main__":
    main()
