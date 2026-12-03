# Built-in modules
import random

# Installed modules
import pygame

# Local modules
from .screen import Screen, ScreenAction
from ..assets import AssetsLoader, Fruit
from ..renderers import (MazeRenderer, HudRenderer,
                         PlayerRenderer, GhostRenderer,
                         CollectiblesRenderer)
from ...validation import GameConfig
from ...backend import (Level, Player, PlayerDir, CellRole,
                        DevLog, Ghost, Collectibles, TileMap)
from ...constants import TILE_PX


class Game(Screen):
    """Game screen that will run all the core pac-man logic."""
    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------
    def __init__(self, assets: AssetsLoader, config: GameConfig,
                 highscore: int, dev_log: DevLog) -> None:
        super().__init__(assets, dev_log)
        self.config = config
        self.assets = assets

        # Renderers
        self.maze_renderer = MazeRenderer(assets)
        self.collectibles_renderer = CollectiblesRenderer(assets)
        self.player_renderer = PlayerRenderer(assets)
        self.ghost_renderer = GhostRenderer(assets)
        self.hud_renderer = HudRenderer(assets)

        # Game data
        self.last_level = config.total_levels
        self.current_level = 1
        self.lives = config.lives
        self.score = 0
        self.highscore = highscore
        self.fruits_collected: list[Fruit] = [Fruit.APPLE] * 7  # temp

        # Level
        self.level = Level(self.config, self.current_level)

        # Objects
        self.rng = random.Random()
        self.player = self.init_player()
        self.ghosts = self.init_ghosts()

        # Collectibles
        self.collectibles = Collectibles(self.level.grid,
                                         self.config)

    def init_player(self) -> Player:
        """Create the player at the level's spawn tile.

        Place the player at the center of the tile
        converted to integer pixel coordinates.

        Returns:
            A new ``Player`` positioned at the spawn tile center.
        """
        col, row = CellRole.PLAYER_SPAWN.value
        return Player(((col + 0.5) * TILE_PX,
                       (row + 0.5) * TILE_PX))

    def init_ghosts(self) -> list[Ghost]:
        """Create one ghost in each corner of the current level.

        Returns:
            A new ``Ghost`` for every home, all sharing the game's
            random generator.
        """
        return [Ghost(home, self.rng) for home in CellRole.ghost_spawns()]

    # ------------------------------------------------------------------
    # Events
    # ------------------------------------------------------------------
    def handle_event(self, event: pygame.event.Event) -> ScreenAction:
        """Handle a pygame event and return the resulting screen action.

        On a key press, return ``ScreenAction.PAUSE`` for the Escape key.
        Otherwise, if the player has no current direction
        (``PlayerDir.NONE``), set the direction from the pressed key.
        Events that are not key presses are ignored.

        Args:
            event: The pygame event to handle.

        Returns:
            ``ScreenAction.PAUSE`` if Escape was pressed, otherwise
            ``ScreenAction.NONE``.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return ScreenAction.PAUSE

            self._handle_player_input(event.key)

            #  temp to be deleted
            if event.key == pygame.K_1:
                self.score += 100
            elif event.key == pygame.K_9:
                return self._advance_level()
            elif event.key == pygame.K_8:
                self.player.die()
        return ScreenAction.NONE

    def _handle_player_input(self, key: int) -> None:
        """Steer the player, or buffer the turn if it is already moving.

        If direction is the same as player's current direction, dont do
        anything.

        Args:
            key: The pygame key code of the pressed key.
        """
        direction = self._direction_from_key(key)
        if direction is None or direction == self.player.direction:
            return
        if self.player.direction == PlayerDir.NONE:
            self.player.direction = direction
            self.player.view_direction = direction
        else:
            self.player.buffer_direction = direction

    def _direction_from_key(self, key: int) -> PlayerDir | None:
        """Return the direction a key stands for, or None if it isn't one."""
        if key in self.UP_KEYS:
            return PlayerDir.UP
        if key in self.DOWN_KEYS:
            return PlayerDir.DOWN
        if key in self.LEFT_KEYS:
            return PlayerDir.LEFT
        if key in self.RIGHT_KEYS:
            return PlayerDir.RIGHT
        return None

    def _advance_level(self) -> ScreenAction:
        """Go to the next level, or win if the last one was just cleared.

        If ``current_level`` is already the last level, leave the state
        unchanged. Otherwise, increment ``current_level`` and load a new
        ``Level`` and ``Collectibles`` and place the player at the
        spawnpoint.

        Returns:
            ``ScreenAction.WIN`` if ``current_level`` is at or beyond
            ``last_level``, otherwise ``ScreenAction.NONE``.
        """
        if self.current_level >= self.last_level:
            return ScreenAction.WIN
        self.current_level += 1
        self.level = Level(self.config, self.current_level)
        self.ghosts = self.init_ghosts()
        self.collectibles = Collectibles(self.level.grid, self.config)
        self.player.respawn(CellRole.PLAYER_SPAWN.value)
        return ScreenAction.NONE

    # ------------------------------------------------------------------
    # Update
    # ------------------------------------------------------------------
    def update(self, dt: float) -> ScreenAction:
        """Advance the level and the player by one time step.

        Update the level and check its outcome. If that yields no screen
        action, update the player, collect the pacgums at the cells it
        reached and handle its death. Losing the last life is only reported
        by the next call, when the level check sees no lives left.

        Args:
            dt (float): Time elapsed since the previous update (assumed to
                be in seconds).

        Returns:
            ScreenAction: ``ScreenAction.GAME_OVER`` if the level time has
                run out or no lives are left; the value returned by
                ``_advance_level`` once all pacgums have been eaten;
                otherwise ``ScreenAction.NONE``.
        """
        action = self._update_level(dt)

        if action == ScreenAction.NONE:
            action = self._update_player(dt)

        return action

    def _update_level(self, dt: float) -> ScreenAction:
        """Update the level and report whether the screen must change.

        Args:
            dt (float): Time elapsed since the previous update.

        Returns:
            ScreenAction: ``ScreenAction.GAME_OVER`` if the level time has
                run out or no lives are left; the value returned by
                ``_advance_level`` if all pacgums have been eaten;
                otherwise ``ScreenAction.NONE``.
        """
        self.level.update(dt)

        if self.level.time_left <= 0 or self.lives <= 0:
            return ScreenAction.GAME_OVER
        elif self.collectibles.pacgum_eaten == self.collectibles.total_pacgum:
            return self._advance_level()
        return ScreenAction.NONE

    def _update_player(self, dt: float) -> ScreenAction:
        """Update the player, collect pacgums and handle its death.

        Move the player, eat the collectible at each cell in
        ``player.cells_reached`` and add the points to the score. When
        ``player.finish_dead()`` is true, remove one life and respawn the
        player at ``CellRole.PLAYER_SPAWN`` if lives remain.

        Args:
            dt (float): Time elapsed since the previous update.

        Returns:
            ScreenAction: Always ``ScreenAction.NONE``.
        """
        self.player.update(dt, self.level)
        player_cell = TileMap.pixel_to_tile(self.player.pos_x,
                                            self.player.pos_y)
        for ghost in self.ghosts:
            ghost.update(dt, self.level, player_cell)

        for cell in self.player.cells_reached:
            points, kind = self.collectibles.eat(cell[0], cell[1])
            self.score += points

        if self.player.finish_dead():
            self.lives -= 1
            if self.lives > 0:
                self.player.respawn(CellRole.PLAYER_SPAWN.value)
        return ScreenAction.NONE

    # ------------------------------------------------------------------
    # Draw
    # ------------------------------------------------------------------
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the whole game screen onto a surface.

        Elements are drawn back to front: the level first, then the
        player, then the HUD, so the HUD is never hidden behind the maze
        or the player.

        Args:
            surface: Surface to draw onto.
        """
        """Draw all things nee"""
        self._draw_level(surface)
        self._display_collectibles(surface)
        self._draw_player(surface)
        self._draw_ghosts(surface)
        self._draw_hub(surface)

    def _draw_level(self, surface: pygame.Surface) -> None:
        """Draw the level maze on the window"""
        self.maze_renderer.display_maze(surface, self.level.grid)

    def _display_collectibles(self, surface: pygame.Surface) -> None:
        """Draw the collectibles of the level on the window"""
        self.collectibles_renderer.display_collectibles(surface,
                                                        self.collectibles)

    def _draw_player(self, surface: pygame.Surface) -> None:
        """Draw the player at its current position on the window"""
        self.player_renderer.display_player(surface, self.player)

    def _draw_ghosts(self, surface: pygame.Surface) -> None:
        """Draw the ghosts at their current position on the window."""
        self.ghost_renderer.display_ghosts(surface, self.ghosts)

    def _draw_hub(self, surface: pygame.Surface) -> None:
        """Draw the hub on the window"""
        self.hud_renderer.display_hud(surface, self.lives,
                                      self.fruits_collected,
                                      self.score, self.highscore,
                                      self.level.time_left,
                                      self.current_level, self.last_level)
