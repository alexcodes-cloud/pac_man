from mazegenerator import MazeGenerator
import pygame


class MazeUI:
    def __init__(self, w: int, h: int, seed: int):
        self.maze = MazeGenerator((w,h), seed=seed)
        """
            return example [[2, 3, 5, 2, 6], [2, 3, 5, 2, 6], [2, 3, 5, 2, 6]]
        """
        self.lvl = 0
        self.padding = 200

    def render(self, surface) -> None:
        """Render Game Logic"""
        running = True
        
        while running:
            surface.fill("skyblue")

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False

            self._draw_maze()

            pygame.display.flip()

        return running

    def _draw_maze(self) -> None:
        """
            Draw maze structure and its component .
        """
        maze_struct = self.maze.maze


    def _ghosts(self) -> None:
        pass

    def _draw_pacgums(self) -> None:
        pass










"""
    maze 

    leaderboard


"""