import arcade
<<<<<<< HEAD:src/game_menu.py
from .game_leaderboard import HighScoresView
=======
>>>>>>> 642e770fb7b874bd4e1e85042735d393d188fb3e:game_menu.py


class StartView(arcade.View):

    def __init__(self):
        super().__init__()
        arcade.set_background_color((10, 10, 40, 255))
        self.hovered = False
        self.hovered_hs = False

        self.pacman_offset = 0
        self.pacman_speed = 25
        self.pacman_direction = 1

        self.logo_scale = 0.55
        self.logo_scale_speed = 0.03
        self.logo_scale_direction = 1

        self.coin_width = 70
        self.coin_speed = 100
        self.coin_direction = -1

        self.border_width = 2
        self.border_speed = 6
        self.border_direction = 1

        self.text_blink = True
        self.text_blink_timer = 0.0

        self.logo = arcade.load_texture(
            "./menu_pics/pacman_logo.png"
        )
        self.normal_pacman = arcade.load_texture(
            "./menu_pics/pacman_normal.png"
        )
        self.reversed_pacman = arcade.load_texture(
            "./menu_pics/pacman_reversed.png"
        )
        self.coin = arcade.load_texture(
            "./menu_pics/coin.png"
        )

    def on_update(self, delta_time):
        self.pacman_offset += (
            self.pacman_speed
            * self.pacman_direction
            * delta_time
        )
        if self.pacman_offset >= 8:
            self.pacman_offset = 8
            self.pacman_direction = -1
        elif self.pacman_offset <= -8:
            self.pacman_offset = -8
            self.pacman_direction = 1

        self.logo_scale += (
            self.logo_scale_speed
            * self.logo_scale_direction
            * delta_time
        )
        if self.logo_scale >= 0.58:
            self.logo_scale = 0.58
            self.logo_scale_direction = -1
        elif self.logo_scale <= 0.52:
            self.logo_scale = 0.52
            self.logo_scale_direction = 1

        self.coin_width += self.coin_speed * self.coin_direction * delta_time
        if self.coin_width <= 1:
            self.coin_width = 1
            self.coin_direction = 1
        elif self.coin_width >= 70:
            self.coin_width = 70
            self.coin_direction = -1

        self.border_width += (
            self.border_speed
            * self.border_direction
            * delta_time
        )
        if self.border_width >= 5:
            self.border_width = 5
            self.border_direction = -1
        elif self.border_width <= 2:
            self.border_width = 2
            self.border_direction = 1

        self.text_blink_timer += delta_time
        if self.text_blink_timer >= 0.5:
            self.text_blink = not self.text_blink
            self.text_blink_timer = 0.0

    def on_draw(self):
        self.clear()
        Width = self.window.width
        Height = self.window.height
        cx = Width / 2
        cy = Height / 2

        # Logo
        arcade.draw_texture_rect(
            self.logo,
            arcade.XYWH(
                cx, Height - 110,
                self.logo.width * self.logo_scale,
                self.logo.height * self.logo_scale,
            ),
        )

        # Pac-Man left
        arcade.draw_texture_rect(
            self.normal_pacman,
            arcade.XYWH(cx - 200, cy + 30 + self.pacman_offset, 160, 160),
        )

        # Pac-Man right
        arcade.draw_texture_rect(
            self.reversed_pacman,
            arcade.XYWH(cx + 200, cy + 30 - self.pacman_offset, 160, 160),
        )

        # Coin
        arcade.draw_texture_rect(
            self.coin,
            arcade.XYWH(cx, cy + 20, self.coin_width, 70),
        )

        # Start button
        btn_color = (255, 220, 0) if self.hovered else (20, 20, 60)
        arcade.draw_rect_filled(arcade.XYWH(cx, cy - 70, 450, 54), btn_color)
        arcade.draw_rect_outline(
            arcade.XYWH(cx, cy - 70, 450, 54),
            (0, 220, 255), int(self.border_width),
        )
        txt_color = (10, 10, 40) if self.hovered else (255, 255, 255)
        arcade.draw_text(
            "PRESS TO START THE GAME",
            cx, cy - 70,
            txt_color, font_size=15,
            anchor_x="center", anchor_y="center", bold=True,
        )

        # highscore button
        hs_btn_color = (255, 220, 0) if self.hovered_hs else (20, 20, 60)
        arcade.draw_rect_filled(
            arcade.XYWH(cx, cy - 160, 450, 54), hs_btn_color
        )
        arcade.draw_rect_outline(
            arcade.XYWH(cx, cy - 160, 450, 54),
            (0, 220, 255), int(self.border_width),
        )
        hs_txt_color = (10, 10, 40) if self.hovered_hs else (255, 255, 255)
        arcade.draw_text(
            "HIGH SCORES LEADERBOARD",
            cx, cy - 160,
            hs_txt_color, font_size=15,
            anchor_x="center", anchor_y="center", bold=True,
        )

        # Blink text
        if self.text_blink:
            arcade.draw_text(
                "INSERT COIN", cx, 28,
                (255, 255, 0), font_size=13,
                anchor_x="center", anchor_y="center", bold=True,
            )

    def on_mouse_motion(self, x, y, dx, dy):
        cx = self.window.width / 2
        cy = self.window.height / 2

        self.hovered = (
            abs(x - cx) <= 225 and
            abs(y - (cy - 70)) <= 27
        )
        self.hovered_hs = (  # NEW
            abs(x - cx) <= 225 and
            abs(y - (cy - 160)) <= 27
        )

    def on_mouse_press(self, x, y, button, modifiers):
        cx = self.window.width / 2
        cy = self.window.height / 2
        if button == arcade.MOUSE_BUTTON_LEFT:
            if abs(x - cx) <= 225 and abs(y - (cy - 70)) <= 27:
                self._start_game()
            elif abs(x - cx) <= 225 and abs(y - (cy - 160)) <= 27:  # NEW
                self._show_high_scores()

    def _start_game(self):
        if not self.window.game:
            self.window.create_new_game()
        else:
            self.window.show_view(self.window.game)

    def _show_high_scores(self):
        self.window.show_view(self.window.board)
