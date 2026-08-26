import arcade


class PacMan:
    def __init__(
            self, hearts: int,
            pacgum: int,
            super_pacgum: int,
            ghost: int,
            x: int = 0, y: int = 0
            ) -> None:

        # Position
        self.x = x
        self.y = y

        # Scores
        self.pacgum = pacgum
        self.super_pacgum = super_pacgum
        self.ghost = ghost

        # heart
        self.hearts = hearts

        # texture
        self.texture = arcade.load_texture("./gif/pac.gif")
        self.left = arcade.load_texture("./gif/left.gif")
        self.right = arcade.load_texture("./gif/right.gif")
        self.up = arcade.load_texture("./gif/up.gif")
        self.down = arcade.load_texture("./gif/down.gif")
        self.image = self.texture
