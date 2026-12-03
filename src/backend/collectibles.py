# Built-in modules
import random

# Local modules
from .enums import CellRole, CollectibleType
from ..validation import GameConfig
from ..constants import WALL_ALL


class Collectibles():
    """Manage the collectible items placed on a level grid.

    Track the remaining pacgums, the super gums and the fruit state, and
    resolve the player eating a pacgum.

    Attributes:
        config (GameConfig): Game configuration providing the pacgum count
            and the points awarded per pacgum.
        level_grid (list[list[int]]): Tile grid of the level.
        pacgum (set[tuple[int, int]]): Remaining pacgum positions as
            ``(col, row)``.
        super_gums (set[tuple[int, int]]): Super gum positions as
            ``(col, row)``.
        fruit_cell (tuple[int, int]): Position of the fruit spawn cell.
        fruit_visible (bool): Whether the fruit is currently visible.
        fruit_time_left (float): Fruit timer, increased by ``update`` while
            the fruit is visible.
        total_pacgum (int): Number of pacgums placed at initialization.
        pacgum_eaten (int): Number of pacgums eaten so far.
    """
    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------
    def __init__(self, grid: list[list[int]], config: GameConfig) -> None:
        """Initialize the collectibles for a level.

        Randomly place the pacgums on the grid and set up the super gums
        and the fruit spawn cell.

        Args:
            grid (list[list[int]]): Tile grid of the level.
            config (GameConfig): Game configuration providing
                ``total_pacgum`` and ``pacgum_points``.
        """
        self.config = config
        self.level_grid = grid

        self.pacgum: set[tuple[int, int]] = self._init_pacgums()
        self.super_gums: set[tuple[int, int]] = set(CellRole.super_gums())

        self.fruit_cell: tuple[int, int] = CellRole.FRUIT_SPAWN.value
        self.fruit_visible = False
        self.fruit_time_left = 0.0

        self.total_pacgum = len(self.pacgum)
        self.pacgum_eaten = 0

    def _init_pacgums(self) -> set[tuple[int, int]]:
        """Pick random positions for the pacgums.

        Choose among the non-wall cells that are not reserved by a
        ``CellRole``. At most ``config.total_pacgum`` positions are
        selected, fewer if there are not enough candidate cells.

        Returns:
            set[tuple[int, int]]: Selected pacgum positions as
                ``(col, row)``.
        """
        reserved: set[tuple[int, int]] = {role.value for role in CellRole}
        candidates = self._get_candidates(reserved)

        count = min(self.config.total_pacgum, len(candidates))

        return set(random.sample(candidates, count))

    def _get_candidates(self, reserved: set[tuple[int, int]]) \
            -> list[tuple[int, int]]:
        """List the grid cells where a pacgum may be placed.

        Args:
            reserved (set[tuple[int, int]]): Positions, as ``(col, row)``,
                to exclude from the result.

        Returns:
            list[tuple[int, int]]: Positions, as ``(col, row)``, of every
                tile that is not ``WALL_ALL`` and not in ``reserved``.
        """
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
    # Player Interactions
    # ------------------------------------------------------------------
    def eat(self, col: int, row: int) -> tuple[int, CollectibleType]:
        if (col, row) in self.pacgum:
            self.pacgum.remove((col, row))
            self.pacgum_eaten += 1
            return self.config.pacgum_points, CollectibleType.PACGUM
        return 0, CollectibleType.NONE

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _get_fruit_time(self, level: int) -> float:
        return 0.0

    def is_level_cleared(self) -> bool:
        """Check whether every pac-gum in the level has been eaten.

        Returns:
            True if ``pacgum_eaten`` is greater than or equal to
            ``total_pacgum``, False otherwise.
        """
        return self.pacgum_eaten >= self.total_pacgum
