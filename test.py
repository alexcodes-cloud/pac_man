import pygame
from mazegenerator import MazeGenerator


left = 0b1000 # W
buttom = 0b0100 # S
top = 0b0001 # # N
right = 0b0010 # E

def get_path(short_path):
    start = (0, 0)
    path = [start]
    
    for dir in short_path:
        
        if dir == "E":
            path.append(
                (path[-1][0] + 1, path[-1][1])
            )
        if dir == "N":
            path.append(
                (path[-1][0], path[-1][1] - 1
            )
        )
        if dir == "W":
            path.append(
                (path[-1][0] - 1, path[-1][1]
            )
        )
        if dir == "S":
            path.append(
                (path[-1][0], path[-1][1] + 1
            )
        )
    return path


def draw_line(
    screen: pygame.Surface, start, end, color
    ):
        x1, y1 = start
        x2, y2 = end

        if y1 == y2:
            step = 1 if x1 < x2 else -1
            for x in range(x1, x2, step):
                screen.set_at((x, y1), color)

        elif x1 == x2:
            step = 1 if y1 < y2 else -1
            for y in range(y1, y2, step):
                screen.set_at((x1, y), color)

def get_screen_pos(x, y) -> tuple:
    pos_x = maze_start_x + x * cell_size
    pos_y = maze_start_y + y * cell_size

    center_x = pos_x + (cell_size - (10)) // 2
    center_y = pos_y + (cell_size - (10)) // 2
    
    return (center_x, center_y)

def draw_maze(screen: pygame.Surface, maze: list[list[int]], x: int, y: int) -> None:
    draw_y = y 

    for row in range(height):
        draw_x = x

        for coll in range(width):
            col = maze[row][coll]
            """draw the maze walls base on the current cell ."""

            if col & top:
                draw_line(screen, (draw_x, draw_y), (draw_x + cell_size, draw_y), color)

            if col & buttom:
                draw_line(screen, (draw_x, draw_y + cell_size), (draw_x + cell_size, draw_y + cell_size), color)

            if col & left:
                draw_line(screen, (draw_x, draw_y), (draw_x, draw_y + cell_size), color)

            if col & right:
                draw_line(screen, (draw_x + cell_size, draw_y), (draw_x + cell_size, draw_y + cell_size), color)

            if (coll, row) in path:
                pygame.draw.circle(
                    screen, "yellow", get_screen_pos(coll, row), 5
                )
            draw_x += cell_size
        draw_y += cell_size


width = 20
height = 15
maze = MazeGenerator(size=(width, height))
maze.generate()
short_path = maze._shortest_path
path = get_path(short_path)
print(path)
print(short_path)

screen = pygame.display.set_mode((1280, 720))
running = True


cell_size = min(
    screen.get_width() // width , (screen.get_height() - 80) // height
)

maze_start_x = (screen.get_width() - (width * cell_size)) // 2
maze_start_y = 80 // 2
color = "red"

while running:
    draw_maze(maze=maze.maze, screen=screen, x=maze_start_x, y=maze_start_y)

    for ev in pygame.event.get():

        if ev.type == pygame.KEYDOWN:
            if ev.key == pygame.K_ESCAPE:
                running = False

        if ev.type == pygame.QUIT:
            running = False
    pygame.display.flip()
