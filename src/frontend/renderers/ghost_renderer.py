# Built-in modules
import time

# Installed modules
import pygame

# Local modules
from ..assets import AssetsLoader
from ...backend import Ghost, GhostStyle, PlayerDir, GhostState
from ...constants import MAZE_HEIGHT_PX, MAZE_WIDTH_PX


class GhostRenderer():
    """Draws the ghosts with their own sprites, centered on the maze.

    Each ghost's sheet holds 2 animation frames per direction, in the order
    right, left, up, down.

    Attributes:
        assets: Loader providing the ghosts sprites.
        frames: Animation frames of each ``GhostStyle``.
    """
    ANIMATION_FPS = 6
    FRAMES_PER_DIRECTION = 2
    DIRECTION_START = {PlayerDir.RIGHT: 0, PlayerDir.LEFT: 2,
                       PlayerDir.UP: 4, PlayerDir.DOWN: 6}
    FLASH_TIME = 2.0
    FLASH_FPS = 4

    def __init__(self, assets: AssetsLoader) -> None:
        self.assets = assets
        self.frames = {
                GhostStyle.HUNTER: self.assets.sprites["BLINKY"],
                GhostStyle.AMBUSHER: self.assets.sprites["PINKY"],
                GhostStyle.WANDERER: self.assets.sprites["INKY"],
                GhostStyle.SHY: self.assets.sprites["CLYDE"],
                }
        self.scared_frames = self.assets.sprites["GHOST_SCARED"]
        self.eaten_frames = self.assets.sprites["GHOST_EATEN"]

    def display_ghosts(self, surface: pygame.Surface,
                       ghosts: list[Ghost]) -> None:
        """Draw every ghost at its position on the maze.

        Args:
            surface: Arcade surface the maze is drawn on.
            ghosts: Ghosts to draw, each in its own sprite.
        """
        origin_x, origin_y = self._maze_origin(surface)
        for ghost in ghosts:
            center = (origin_x + ghost.pos_x, origin_y + ghost.pos_y)
            sprite = self._current_frame(ghost)
            surface.blit(sprite, sprite.get_rect(center=center))

    def _maze_origin(self, surface: pygame.Surface) -> tuple[int, int]:
        """Top-left of the maze when centered on the surface."""
        return ((surface.get_width() - MAZE_WIDTH_PX) // 2,
                (surface.get_height() - MAZE_HEIGHT_PX) // 2)

    def _wiggle(self) -> int:
        """Return the animation step, 0 or 1 at ``ANIMATION_FPS``."""
        ticks = int(time.monotonic() * 1000)
        return ticks * self.ANIMATION_FPS // 1000 % self.FRAMES_PER_DIRECTION

    def _scared_frame(self, ghost: Ghost) -> pygame.Surface:
        """Return the frame of a frightened ghost.

        Blue while plenty of fear time is left, during the last ``FLASH_TIME``
        seconds it alternates between blue and white at ``FLASH_FPS``.

        Args:
            ghost: Frightened ghost whose timer decides the color.

        Returns:
            The frame to blit.
        """
        white = 0
        if ghost.frightened_timer < self.FLASH_TIME:
            ticks = int(time.monotonic() * 1000)
            white = ticks * self.FLASH_FPS // 1000 % 2 * 2
        return self.scared_frames[white + self._wiggle()]

    def _current_frame(self, ghost: Ghost) -> pygame.Surface:
        """Return the frame to draw for a ghost.

        Picks the two frames that face the ghost's direction, then alternates
        between them at ``ANIMATION_FPS``. A ghost without direction faces
        right.

        Args:
            ghost: Ghost whose style and direction decide the frame.

        Returns:
            The frame to blit.
        """
        if ghost.state is GhostState.EATEN:
            start = self.DIRECTION_START.get(ghost.direction, 0)
            return self.eaten_frames[start // self.FRAMES_PER_DIRECTION]
        elif ghost.state is GhostState.FRIGHTENED:
            return self._scared_frame(ghost)
        frames = self.frames[ghost.style]
        start = self.DIRECTION_START.get(ghost.direction, 0)
        return frames[start + self._wiggle()]
