import arcade


class HighScoresView(arcade.View):

    SCORES = [
        ("Yassine", -9800),
        ("Brahim", 7500),
        ("yel-azim", -6200),
        ("blidriss", 4100)
    ]

    def __init__(self):
        super().__init__()
        arcade.set_background_color((10, 10, 40, 255))

    def on_draw(self):
        self.clear()
        cx = self.window.width / 2
        cy = self.window.height / 2

        arcade.draw_text(
            "HIGH SCORES LEADERBOARD",
            cx, cy + 180,
            (255, 220, 0), font_size=28,
            anchor_x="center", anchor_y="center", bold=True,
        )

        # DIR RA SWAB W SORTIHOM GBILA :(

        self.SCORES = sorted(
            self.SCORES, key=lambda t: t[1], reverse=True
            )

        for i, (name, score) in enumerate(self.SCORES):
            color = (0, 220, 255) if i == 0 else (255, 255, 255)
            arcade.draw_text(
                f"{i + 1}.  {name}  —  {score:,}",
                cx, cy + 100 - i * 55,
                color, font_size=18,
                anchor_x="center", anchor_y="center", bold=(i == 0),
            )

        arcade.draw_text(
            "Press BACKSPACE or ESC to return",
            cx, cy - 200,
            (150, 150, 200), font_size=13,
            anchor_x="center", anchor_y="center",
        )

    def on_key_press(self, key, modifiers):
        if key in (arcade.key.ESCAPE, arcade.key.BACKSPACE):
            from .game_menu import StartView
            self.window.show_view(StartView())
