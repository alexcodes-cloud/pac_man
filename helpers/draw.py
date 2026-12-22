from pygame import Surface

class Drawer:

    @staticmethod
    def draw_line(
        srceen1: Surface, start: tuple,
        end: tuple, color: str
    ) -> None:
        x1, y1 = start
        x2, y2 = end

        if y1 == y2:
            step = 1 if x1 < x2 else -1
            for x in range(x1, x2 + 1, step):
                srceen1.set_at((x, y1), color)

        elif x1 == x2:
            step = 1 if y1 < y2 else -1
            for y in range(y1, y2 + 1, step):
                srceen1.set_at((x1, y), color)

    @staticmethod
    def draw_rect(
            surface: Surface, x: int, y: int,
            w: int, h: int, color: str
    ) -> None:

        for row in range(y, y + h):
            Drawer.draw_line(surface, (x, row), (x + w, row), color)
