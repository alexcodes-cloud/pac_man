import arcade

class PacMan:
    def __init__(
            self, hearts, pacgum, super_pacgum, ghost, x=0, y=0
        ):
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
        self.texture = arcade.load_texture("/home/blidriss/Desktop/pac_man/gif/pac.gif")
        self.left = arcade.load_texture("/home/blidriss/Desktop/pac_man/gif/left.gif")
        self.right = arcade.load_texture("/home/blidriss/Desktop/pac_man/gif/right.gif")
        self.up = arcade.load_texture("/home/blidriss/Desktop/pac_man/gif/up.gif")
        self.down = arcade.load_texture("/home/blidriss/Desktop/pac_man/gif/down.gif")
        self.image = self.texture

