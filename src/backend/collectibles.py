# Built-in modules
import random

# Local modules
from .enums import CellRole
from .dev_log import DevLog
from ..validation import GameConfig
from ..constants import WALL_ALL


class Collectibles():
    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------
    def __init__(self, grid: list[list[int]], config: GameConfig,
                 dev_log: DevLog) -> None:
        self.config = config
        self.level_grid = grid
        self.dev_log = dev_log

        self.pacgum: set[tuple[int, int]] = self._init_pacgums()
        self.super_gums: set[tuple[int, int]] = set(CellRole.super_gums())

        self.fruit_cell: tuple[int, int] = CellRole.FRUIT_SPAWN.value
        self.fruit_visible = False
        self.fruit_time_left = 0.0

        self.total_pacgum = len(self.pacgum)
        self.eaten = 0

    def _init_pacgums(self) -> set[tuple[int, int]]:
        reserved: set[tuple[int, int]] = {role.value for role in CellRole}
        candidates = self._get_candidates(reserved)

        count = min(self.config.total_pacgum, len(candidates))

        return set(random.sample(candidates, count))

    def _get_candidates(self, reserved: set[tuple[int, int]]) \
            -> list[tuple[int, int]]:
        candidates = list()

        for row, line in enumerate(self.level_grid):
            for col, tile in enumerate(line):
                if tile != WALL_ALL and (col, row) not in reserved:
                    candidates.append((col, row))
        return candidates

    # ------------------------------------------------------------------
    # Update
    # ------------------------------------------------------------------
    def update(self, dt: float, level: int) -> None:
        self._fruit_state(dt)
        if self.fruit_visible:
            self.fruit_time_left += dt

    def _fruit_state(self, dt: float) -> None:
        ...

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _get_fruit_time(self, level: int) -> float:
        return 0.0
