# Installed modules
import pygame

# Local modules
from ..assets import AssetsLoader
from ...backend import Level  # , CellRole
# from ...constants import MAZE_HEIGHT_PX, MAZE_WIDTH_PX


class CollectiblesRenderer():
    ANIMATION_FPS = 10

    def __init__(self, assets: AssetsLoader) -> None:
        self.assets = assets

    def display_collectibles(self, surface: pygame.Surface,
                             level: Level) -> None:
        ...
