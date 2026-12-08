# Built-in modules
from typing import Any

# Installed modules
import pytest

# Local modules
from src.backend import Collectibles, CollectibleType
from src.backend.enums import CellRole, Fruit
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

CORNERS = {(0, 0), (MAZE_COLS - 1, 0),
           (0, MAZE_ROWS - 1), (MAZE_COLS - 1, MAZE_ROWS - 1)}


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


class TestSuperGums:
    def test_4_super_gums(self) -> None:
        collectibles = build(open_grid())
        assert len(collectibles.super_gums) == 4

    def test_super_gums_are_the_four_corners(self) -> None:
        collectibles = build(open_grid())
        assert collectibles.super_gums == CORNERS

    def test_match_the_cell_roles(self) -> None:
        collectibles = build(open_grid())
        assert collectibles.super_gums == set(CellRole.super_gums())

    def test_placed_even_when_every_cell_is_blocked(self) -> None:
        collectibles = build(grid_with_open_cells(set()))
        assert collectibles.super_gums == CORNERS

    def test_never_share_a_cell_with_a_pacgum(self) -> None:
        collectibles = build(open_grid(), total_pacgum=100)
        assert collectibles.super_gums.isdisjoint(collectibles.pacgum)

    def test_not_affected_by_pacgum_count(self) -> None:
        collectibles = build(open_grid(), total_pacgum=2)
        assert collectibles.super_gums == CORNERS

    @pytest.mark.parametrize("corner", sorted(CORNERS))
    def test_eat_returns_points_and_kind(self, corner: Cell) -> None:
        collectibles = build(open_grid())
        points, kind = collectibles.eat(corner, 1)
        assert points == VALID_CONFIG["super_pacgum_points"]
        assert kind == CollectibleType.SUPER_PACGUM

    @pytest.mark.parametrize("corner", sorted(CORNERS))
    def test_eat_removes_only_that_super_gum(self, corner: Cell) -> None:
        collectibles = build(open_grid())
        collectibles.eat(corner, 1)
        assert collectibles.super_gums == CORNERS - {corner}

    def test_eating_twice_gives_nothing(self) -> None:
        collectibles = build(open_grid())
        collectibles.eat((0, 0), 1)
        assert collectibles.eat((0, 0), 1) == (0, CollectibleType.NONE)

    def test_does_not_count_as_a_pacgum_eaten(self) -> None:
        collectibles = build(open_grid())
        collectibles.eat((0, 0), 1)
        assert collectibles.pacgum_eaten == 0


class TestFruits:
    @pytest.mark.parametrize("level,expected", [
        (0, (Fruit.CHERRY, 100)),
        (1, (Fruit.CHERRY, 100)),
        (2, (Fruit.STRAWBERRY, 300)),
        (3, (Fruit.ORANGE, 500)),
        (4, (Fruit.APPLE, 700)),
        (5, (Fruit.MELON, 1000)),
        (6, (Fruit.SHIP, 2000)),
        (7, (Fruit.BELL, 3000)),
        (8, (Fruit.KEY, 5000)),
        (10, (Fruit.KEY, 5000)),
        (100, (Fruit.KEY, 5000)),
    ])
    def test_fruit_per_level(self, level: int,
                             expected: tuple[Fruit, int]) -> None:
        collectibles = build(open_grid())
        assert collectibles.fruit_for_level(level) == expected
