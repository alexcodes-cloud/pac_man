from helpers.loder import Loader


class PacMan:
    """A class used to define pac-man state and its movement style"""
    def __init__(self, x: int, y: int, v_x: float, v_y: float) -> None:
        """Set Pac-Man's starting grid and pixel position

        Args:
            x: Starting grid column
            y: Starting grid row
            v_x: Starting pixel x coordinate
            v_y: Starting pixel y coordinate
        """

        self.speed = 250
        self.eat = 0
        self._init_position(x, y, v_x, v_y)
        self.moving = False
        self._set_directions()
        self.direction: str = "start"
        self.next_direction: str = self.direction

    def _init_position(
        self, x: int, y: int, v_x: float, v_y: float,
    ) -> None:
        """Initialize grid and pixel position fields

        Args:
            x: Grid column to place Pac-Man at
            y: Grid row to place Pac-Man at
            v_x: Pixel x coordinate to place Pac-Man at
            v_y: Pixel y coordinate to place Pac-Man at
        """
        self.x: int = x
        self.y: int = y
        self.visual_x: float = v_x
        self.visual_y: float = v_y
        self.target_x:  int = x
        self.target_y: int = y
        self.target_pxl_x: float = v_x
        self.target_pxl_y: float = v_y

    def get_direction(self, x: int, y: int) -> str:
        """Translate a target cell into a direction name

        Args:
            x: Target grid column
            y: Target grid row

        Returns:
            The direction name (ex: ``"right"``, ``"up"``) that would
            move Pac-Man from his current cell to ``(x, y)``
        """

        new_x = x - self.x
        new_y = y - self.y

        return self.directions_to_str[(new_x, new_y)]

    def move(
        self, x: int, y: int, target_pxl_x: int,
        target_pxl_y: int
    ) -> None:
        """Start moving Pac-Man toward a target cell.

        Args:
            x: Target grid column
            y: Target grid row
            target_pxl_x: Target pixel x coordinate to animate toward
            target_pxl_y: Target pixel y coordinate to animate toward
        """

        if self.moving:
            self.next_direction = self.get_direction(x, y)
            return

        if x > self.x:
            self.image = self.right
        elif x < self.x:
            self.image = self.left
        elif y > self.y:
            self.image = self.down
        elif y < self.y:
            self.image = self.up

        self.target_pxl_x = target_pxl_x
        self.target_pxl_y = target_pxl_y

        self.target_x = x
        self.target_y = y

        self.moving = True

    def get_position(self) -> tuple[int, int]:
        """Get Pac-Man's current grid position

        Returns:
            The ``(x, y)`` grid cell Pac-Man currently occupies
        """

        return (self.x, self.y)

    def get_next_position(self, direction: str) -> tuple[int, int]:
        """Compute the grid cell one step away in a given direction

        Args:
            direction: A direction name (e.g. ``"right"``, ``"up"``)

        Returns:
            The ``(x, y)`` grid cell to Pac-Man's current
            position in that direction.
        """

        d_x, d_y = self.set_of_directions[direction]

        return (self.x + d_x, self.y + d_y)

    def update(self, dt: float) -> None:
        """Advance Pac-Man's movement animation by one frame

        Args:
            dt: Elapsed time in seconds since the last frame
        """

        if not self.moving:
            return

        distance = self.speed * dt

        dx: float = self.target_pxl_x - self.visual_x
        dy: float = self.target_pxl_y - self.visual_y

        if abs(dx) <= distance and abs(dy) <= distance:
            self.visual_x = self.target_pxl_x
            self.visual_y = self.target_pxl_y

            self.x = int(self.target_x)
            self.y = int(self.target_y)

            self.moving = False
            return

        if dx != 0:
            self.visual_x += (1 if dx > 0 else -1) * distance

        if dy != 0:
            self.visual_y += (1 if dy > 0 else -1) * distance

    def set_direction(self, direction: str) -> None:
        """Save the direction Pac-Man should move in next

        Args:
            direction: A direction name (from an arrow-key or WASD
                press), Ignored if not a valid direction.
        """

        if direction in self.set_of_directions:
            self.next_direction = direction

    def _set_directions(self) -> None:
        """Load all pac-man images for all directions
        """

        self.start = Loader.load_image(
            "characters/images/pacman_images/start.png"
        )
        self.down = Loader.load_image(
            "characters/images/pacman_images/down.png"
        )
        self.right = Loader.load_image(
            "characters/images/pacman_images/right.png"
        )
        self.left = Loader.load_image(
            "characters/images/pacman_images/left.png"
        )
        self.up = Loader.load_image(
            "characters/images/pacman_images/up.png"
        )
        self.image = self.start

        self.images = {
            "right": self.right,
            "left": self.left,
            "up": self.up,
            "down": self.down,
            "start": self.start
        }

        self.set_of_directions = {
            "right": (1, 0),
            "left": (-1, 0),
            "up": (0, -1),
            "down": (0, 1),
            "start": (0, 0)
        }

        self.directions_to_str = {
            dir: name
            for name, dir in self.set_of_directions.items()
        }

    def sync_visual_position(self, screen_x: float, screen_y: float) -> None:
        """Set Pac-Man's visual position to a given screen position

        Args:
            screen_x: The x position on the screen
            screen_y: The y position on the screen
        """

        self.visual_x = screen_x
        self.visual_y = screen_y
        self.target_pxl_x = screen_x
        self.target_pxl_y = screen_y
