# Built-in modules
from typing import Any

# Installed modules
import pytest

# Local modules
from src.backend import Collectibles
from src.backend.enums import CellRole
from src.constants import MAZE_COLS, MAZE_ROWS, WALL_ALL
from src.validation import GameConfig

VALID_CONFIG: dict[str, Any] = {
    "highscores_path": "data/highscores.json",
    "lives": 3,
    "total_levels": 9,
    "total_pacgum": 42,
    "pacgum_points": 10,
    "super_pacgum_points": 50,
    "ghost_points": 200,
    "level_time_limit": 90,
    "retro_shader": "on",
}

Cell = tuple[int, int]


def make_config(total_pacgum: int = 42) -> GameConfig:
    """Build a valid config with a custom pacgum count."""
    return GameConfig(**{**VALID_CONFIG, "total_pacgum": total_pacgum})


def open_grid() -> list[list[int]]:
    """Maze-sized grid where no cell is blocked."""
    return [[0] * MAZE_COLS for _ in range(MAZE_ROWS)]


def grid_with_open_cells(open_cells: set[Cell]) -> list[list[int]]:
    """Maze-sized grid where only ``open_cells`` are not fully blocked."""
    return [[0 if (col, row) in open_cells else WALL_ALL
             for col in range(MAZE_COLS)]
            for row in range(MAZE_ROWS)]


def build(grid: list[list[int]], total_pacgum: int = 42) -> Collectibles:
    return Collectibles(grid, make_config(total_pacgum))


class TestPacGums:
    def test_count_matches_config(self) -> None:
        collectibles = build(open_grid(), total_pacgum=42)
        assert len(collectibles.pacgum) == 42

    def test_total_pacgum_attribute_matches_placed(self) -> None:
        collectibles = build(open_grid(), total_pacgum=30)
        assert collectibles.total_pacgum == len(collectibles.pacgum) == 30

    def test_never_on_fixed_cells(self) -> None:
        reserved = {role.value for role in CellRole}
        collectibles = build(open_grid(), total_pacgum=100)
        assert collectibles.pacgum.isdisjoint(reserved)

    def test_never_on_fully_blocked_cells(self) -> None:
        reserved = {role.value for role in CellRole}
        free = {(col, row) for col in range(MAZE_COLS)
                for row in range(MAZE_ROWS)} - reserved
        open_cells = set(sorted(free)[:20])
        collectibles = build(grid_with_open_cells(open_cells),
                             total_pacgum=100)
        assert collectibles.pacgum <= open_cells

    def test_count_clamped_to_available_cells(self) -> None:
        reserved = {role.value for role in CellRole}
        free = {(col, row) for col in range(MAZE_COLS)
                for row in range(MAZE_ROWS)} - reserved
        open_cells = set(sorted(free)[:5])
        collectibles = build(grid_with_open_cells(open_cells),
                             total_pacgum=100)
        assert collectibles.pacgum == open_cells

    def test_no_open_cells_gives_no_pacgums(self) -> None:
        collectibles = build(grid_with_open_cells(set()), total_pacgum=10)
        assert collectibles.pacgum == set()

    def test_all_pacgums_inside_the_grid(self) -> None:
        collectibles = build(open_grid(), total_pacgum=100)
        assert all(0 <= col < MAZE_COLS and 0 <= row < MAZE_ROWS
                   for col, row in collectibles.pacgum)

    def test_positions_are_unique(self) -> None:
        collectibles = build(open_grid(), total_pacgum=100)
        assert len(collectibles.pacgum) == 100

    @pytest.mark.parametrize("count", [2, 10, 50, 100])
    def test_various_counts(self, count: int) -> None:
        collectibles = build(open_grid(), total_pacgum=count)
        assert len(collectibles.pacgum) == count
