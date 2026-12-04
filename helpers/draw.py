from pygame import Surface


def draw_line(
        surface: Surface, x1: int, y1: int,
        x2: int, y2: int, color: tuple
) -> None:
    """Bresenham's Line Algorithm."""
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy

    while True:
        surface.set_at((x1, y1), color)
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy


def draw_rect(
        surface: Surface, x: int, y: int,
        w: int, h: int, color: tuple,
        fill: bool = False, border_radius: int = 0
) -> None:
    r = min(border_radius, w // 2, h // 2)

    if fill:
        for row in range(y, y + h):
            if r > 0:
                if row < y + r:
                    clip = r - int((r*r - (r - (row - y) - 1)**2) ** 0.5)
                elif row >= y + h - r:
                    clip = r - int((r*r - (r - (y + h - row) - 1 + 1)**2) ** 0.5)
                else:
                    clip = 0
            else:
                clip = 0
            draw_line(surface, x + clip, row, x + w - 1 - clip, row, color)

    else:
        """top"""
        draw_line(surface, x + r, y, x + w - 1 - r, y, color)
        """bottom"""
        draw_line(surface, x + r, y + h - 1, x + w - 1 - r, y + h - 1, color)
        """left"""
        draw_line(surface, x, y + r, x, y + h - 1 - r,  color)
        """right"""
        draw_line(surface, x + w - 1, y + r, x + w - 1, y + h - 1 - r, color)

        _draw_quarter(surface, x + r, y + r, r, color, 'tl')
        _draw_quarter(surface, x + w - 1 - r, y + r, r, color, 'tr')
        _draw_quarter(surface, x + r, y + h - 1 - r, r, color, 'bl')
        _draw_quarter(surface, x + w - 1 - r, y + h - 1 - r, r, color, 'br')


def _draw_quarter(
        surface: Surface, cx: int, cy: int,
        r: int, color: tuple, quadrant: str
) -> None:
    """Bresenham quarter-circle for one rounded corner."""
    x, y, d = 0, r, 3 - 2 * r
    while x <= y:
        pts = {
            'tl': [(-y, -x), (-x, -y)],
            'tr': [( y, -x), ( x, -y)],
            'bl': [(-y,  x), (-x,  y)],
            'br': [( y,  x), ( x,  y)],
        }[quadrant]
        for a, b in pts:
            surface.set_at((cx + a, cy + b), color)
        d += 4 * x + 6 if d < 0 else 4 * (x - y) + 10
        x += 1
        if d >= 0:
            y -= 1


def draw_circle(
        surface: Surface, cx: int, cy: int,
        r: int, color: tuple, fill: bool = False
) -> None:
    """Bresenham's Circle Algorithm — outline or filled."""
    x, y, d = 0, r, 3 - 2 * r

    while x <= y:
        if fill:
            draw_line(surface, cx - x, cy + y, cx + x, cy + y, color)
            draw_line(surface, cx - x, cy - y, cx + x, cy - y, color)
            draw_line(surface, cx - y, cy + x, cx + y, cy + x, color)
            draw_line(surface, cx - y, cy - x, cx + y, cy - x, color)
        else:
            for a, b in [
                (x, y), (-x, y), (x, -y), (-x, -y),
                (y, x), (-y, x), (y, -x), (-y, -x),
            ]:
                surface.set_at((cx + a, cy + b), color)

        d += 4 * x + 6 if d < 0 else 4 * (x - y) + 10
        x += 1
        if d >= 0:
            y -= 1