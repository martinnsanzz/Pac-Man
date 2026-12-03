# Installed modules
import pygame

# Local modules
from ..assets import AssetsLoader
from ...backend import Collectibles, TileMap
from ...constants import MAZE_WIDTH_PX, MAZE_HEIGHT_PX


class CollectiblesRenderer():
    """Draw the collectibles of a level on top of the maze.

    Attributes:
        assets: Loader providing the collectible sprites.
    """
    ANIMATION_FPS = 10
    PACGUM_COLOR = (233, 235, 204)

    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------
    def __init__(self, assets: AssetsLoader) -> None:
        """Store the assets used to draw the collectibles.

        Args:
            assets: Loader providing the collectible sprites.
        """
        self.assets = assets

    # ------------------------------------------------------------------
    # Draw
    # ------------------------------------------------------------------
    def display_collectibles(self, surface: pygame.Surface,
                             collectibles: Collectibles) -> None:
        """Draw every collectible that is still on the board.

        Args:
            surface: Surface to draw on.
            collectibles: Collectibles of the current level.
        """
        self._display_pacgums(surface, collectibles.pacgum)

    def _display_pacgums(self, surface: pygame.Surface,
                         pacgums: set[tuple[int, int]]) -> None:
        """Render all active pacgums onto the given surface.

        Args:
            surface: Surface to draw on.
            pacgums: ``(col, row)`` cells that still have a pacgum.
        """
        origin = self._maze_origin(surface)
        pacgum_surface = self._create_scaled_circle(
            radius=20, scale=0.2, color=self.PACGUM_COLOR
        )

        for pacgum in pacgums:
            center_pos = self._get_tile_screen_center(pacgum, origin)
            circle_rect = pacgum_surface.get_rect(center=center_pos)
            surface.blit(pacgum_surface, circle_rect)

    # ------------------------------------------------------------------
    # Shapes
    # ------------------------------------------------------------------
    def _create_scaled_circle(self, radius: int, scale: float,
                              color: tuple[int, int, int]) -> pygame.Surface:
        """Create a transparent surface with a pre-scaled circle.

        The circle is drawn at ``radius`` and then shrunk with scaling.

        Args:
            radius: Radius in pixels of the circle before scaling.
            scale: Factor applied to the surface after drawing.
            color: RGB color of the circle.

        Returns:
            The scaled surface.
        """
        diameter = radius * 2
        circle_surf = pygame.Surface((diameter, diameter))
        pygame.draw.circle(circle_surf, color, (radius, radius), radius)

        new_size = (int(diameter * scale), int(diameter * scale))
        return pygame.transform.scale(circle_surf, new_size)

    # ------------------------------------------------------------------
    # Layout
    # ------------------------------------------------------------------
    def _get_tile_screen_center(self, tile: tuple[int, int],
                                origin: tuple[int, int]) -> tuple[int, int]:
        """Convert maze grid coordinates into screen pixel coordinates.

        Args:
            tile: ``(col, row)`` cell in the maze.
            origin: Top-left pixel of the maze on the surface.

        Returns:
            The ``(x, y)`` pixel of the cell's center on the surface.
        """
        px, py = TileMap.tile_center(tile[0], tile[1])
        return origin[0] + px, origin[1] + py

    def _maze_origin(self, surface: pygame.Surface) -> tuple[int, int]:
        """Top-left of the maze when centered on the surface.

        Args:
            surface: Surface the maze is drawn on.

        Returns:
            The ``(x, y)`` pixel of the maze's top-left corner on the
            surface.
        """
        return ((surface.get_width() - MAZE_WIDTH_PX) // 2,
                (surface.get_height() - MAZE_HEIGHT_PX) // 2)
