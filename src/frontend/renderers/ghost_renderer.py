# Installed modules
import pygame

# Local modules
from ..assets import AssetsLoader
from ...backend import Ghost
from ..screens.screen import Color
from ...constants import SPRITE_PX, MAZE_HEIGHT_PX, MAZE_WIDTH_PX


class GhostRenderer():
    """Draws the ghosts on the maze."""
    # TESTING WHILE THERE IS NO SPRITES
    COLORS: list[Color] = [(255, 0, 0),
                           (255, 102, 255),
                           (255, 128, 0),
                           (102, 255, 255)]
    RADIUS = SPRITE_PX // 2

    def __init__(self, assets: AssetsLoader) -> None:
        self.assets = assets

    def display_ghosts(self, surface: pygame.Surface,
                       ghosts: list[Ghost]) -> None:
        """Draw every ghost at its position on the maze.

        Args:
            surface: Arcade surface the maze is drawn on.
            ghosts: Ghosts to draw, each in its own color.
        """
        origin_x, origin_y = self._maze_origin(surface)
        for i, ghost in enumerate(ghosts):
            center = (origin_x + ghost.pos_x, origin_y + ghost.pos_y)
            pygame.draw.circle(surface, self.COLORS[i % len(self.COLORS)],
                               center, self.RADIUS)

    def _maze_origin(self, surface: pygame.Surface) -> tuple[int, int]:
        """Top-left of the maze when centered on the surface."""
        return ((surface.get_width() - MAZE_WIDTH_PX) // 2,
                (surface.get_height() - MAZE_HEIGHT_PX) // 2)
