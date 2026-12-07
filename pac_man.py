import sys
import pygame
from config.game_parser import Config_Parser, ParseError
from Views.maze_ui import MazeUI
from Views.menu_view import Menu
from characters.player import PacMan


class GameManager:

    def __init__(self, config_file: str) -> None:
        pygame.init()
        self.screen = pygame.display.set_mode(size=(1280, 720))

        self.game_config = Config_Parser.parse_config(config_file)

        self.VIEWS = {
            "menu": Menu(self.screen),
            "leaderboard": "",
            "maze": MazeUI(self.screen, self.game_config),
            "name_page": "",
        }

        self.view = self.VIEWS.get("menu")
        self.running = False
        self.current_direction = None
        self.next_direction = None

        self.run()

    def run(self) -> None:
        self.running = True

        clock = pygame.time.Clock()
        move_timer = 0
        ghost_timer = 0

        MOVE_DELAY  = 200
        GHOST_DELAY = 500

        DIR_MAP = {
            pygame.K_UP:    (0, -1), pygame.K_w: (0, -1),
            pygame.K_DOWN:  (0,  1), pygame.K_s: (0,  1),
            pygame.K_LEFT:  (-1, 0), pygame.K_a: (-1, 0),
            pygame.K_RIGHT: (1,  0), pygame.K_d: (1,  0),
        }

        DIRECTION_KEYS = (
            pygame.K_UP, pygame.K_w,
            pygame.K_DOWN, pygame.K_s,
            pygame.K_LEFT, pygame.K_a,
            pygame.K_RIGHT, pygame.K_d,
        )

        while self.running:
            dt = clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.KEYDOWN:
                    if event.key in DIRECTION_KEYS:
                        self.next_direction = event.key

                        # First keypress ever — seed current_direction immediately
                        # so the player doesn't have to wait for a lucky timer tick
                        if self.current_direction is None:
                            self.current_direction = event.key
                    else:
                        switch = self.view.handle_event(event)
                        if switch:
                            if switch == "exit":
                                self.running = False
                            else:
                                self.view = self.VIEWS[switch]

                # ← KEYUP block removed entirely:
                #   releasing a key never stops Pac-Man, only walls do.

            if isinstance(self.view, MazeUI):
                move_timer  += dt
                ghost_timer += dt

                if move_timer >= MOVE_DELAY:
                    move_timer -= MOVE_DELAY
                    self._do_move()

                if ghost_timer >= GHOST_DELAY:
                    ghost_timer -= GHOST_DELAY
                    pacman_pos = (self.view.game.pacman.x, self.view.game.pacman.y)
                    blinky_pos = (self.view.game.Blinky.x, self.view.game.Blinky.y)
                    pacman_dir = DIR_MAP.get(self.current_direction, (0, 0))

                    for ch in self.view.game.characters:
                        if not isinstance(ch, PacMan):
                            ch.update(pacman_pos, pacman_dir, blinky_pos, self.view.game.maze)

                self.view.game.check_ghost_lose()
                self.view.game.resume_time()

            self.view.render(dt)
            pygame.display.flip()

    # ------------------------------------------------------------------ #

    def _do_move(self) -> None:
        """
        Try next_direction first (the key the player just pressed).
        If it's blocked, keep going in current_direction instead.
        Only commit to the new direction when it actually succeeds.
        """
        moved = False

        if self.next_direction is not None:
            moved = self._try_move(self.next_direction)
            if moved:
                self.current_direction = self.next_direction   # lock in the turn

        if not moved and self.current_direction is not None:
            self._try_move(self.current_direction)

    def _can_move(self, direction: int) -> bool:
        """
        Check walls at the CURRENT position BEFORE moving.
        This is the fix — the old code checked walls after moving (wrong cell).
        """
        game = self.view.game
        x, y = game.pacman.x, game.pacman.y

        if direction in (pygame.K_RIGHT, pygame.K_d):
            return x + 1 < game.width  and not (game.maze[y][x] & game.EAST)
        if direction in (pygame.K_LEFT,  pygame.K_a):
            return x - 1 >= 0          and not (game.maze[y][x] & game.WEST)
        if direction in (pygame.K_UP,    pygame.K_w):
            return y - 1 >= 0          and not (game.maze[y][x] & game.NORTH)
        if direction in (pygame.K_DOWN,  pygame.K_s):
            return y + 1 < game.height and not (game.maze[y][x] & game.SOUTH)
        return False

    def _try_move(self, direction: int) -> bool:
        """Check, then move. Returns True only if the move happened."""
        if not self._can_move(direction):
            return False

        switch = self.view.handle_event(self._make_key_event(direction))
        if switch:
            if switch == "exit":
                self.running = False
            else:
                self.view = self.VIEWS[switch]
        return True

    def _make_key_event(self, key: int) -> pygame.event.Event:
        return pygame.event.Event(pygame.KEYDOWN, {"key": key, "mod": 0, "unicode": ""})


try:
    manager = GameManager(sys.argv[1])
except ParseError as e:
    print(e)
except KeyboardInterrupt:
    print("CTRL + C")