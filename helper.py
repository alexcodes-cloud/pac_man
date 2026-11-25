from typing import Any


def draw_line(
        s_x: int, s_y:int,
        e_x: int, e_y:int,
        color: Any, surface: Any
) -> None:
    """
        Method for drawing line with start (x, y) to end (x, y) with specifide color
    """
    for x, y in zip(range(s_x, s_y), range(e_x, e_y)):
        surface.set_at((x, y), color)
