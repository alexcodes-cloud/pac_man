import arcade
from game_menu import StartView

CELL_SIZE = 32
WIDTH = 20 * CELL_SIZE
HEIGHT = 20 * CELL_SIZE


def main():
    window = arcade.Window(WIDTH, HEIGHT, "Maze", resizable=True)
    window.background_color = arcade.color.BLACK
    window.show_view(StartView())
    arcade.run()


if __name__ == "__main__":
    main()
