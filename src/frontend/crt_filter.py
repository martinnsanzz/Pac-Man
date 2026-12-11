# Installed modules
import pygame


class CrtFilter:
    """Makes the arcade look like an old CRT screen.

        Attributes:
            overlay: Image multiplied over the screen. White keeps a pixel
            unchanged, darker colors dim it.
    """
    LINE_GAP = 3  # px between dark lines
    LINE_COLOR = (150, 150, 150)

    def __init__(self, size: tuple[int, int]) -> None:
        self.overlay = self._build_overlay(size)

    def _build_overlay(self, size: tuple[int, int]) -> pygame.Surface:
        """Build the overlay: white with a dark line every ``LINE_GAP`` rows.

        Args:
            size: Width and height of the area to cover, in px.

        Returns:
            The finished overlay.
        """
        overlay = pygame.Surface(size)
        overlay.fill((255, 255, 255))

        width, height = size
        for y in range(0, height, self.LINE_GAP):
            pygame.draw.line(overlay, self.LINE_COLOR,
                             (0, y), (width - 1, y))
        return overlay

    def apply(self, surface: pygame.Surface,
              topleft: tuple[int, int]) -> None:
        """Draw the filter over part of a surface.

        Args:
            surface: Surface to darken.
            topleft: Top left corner of the area to cover.
        """
        surface.blit(self.overlay, topleft,
                     special_flags=pygame.BLEND_RGB_MULT)
