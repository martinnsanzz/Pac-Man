# Installed modules
import pygame

# Local modules
from .screen import Screen, ScreenAction
from ..assets import AssetsLoader, Fruit
from ..renderers import (MazeRenderer, HudRenderer,
                         PlayerRenderer, CollectiblesRenderer)
from ...validation import GameConfig
from ...backend import (Level, Player, PlayerDir, CellRole,
                        Collectibles, DevLog)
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
        self.player = self.init_player()

        # Collectibles
        self.collectibles = Collectibles(self.level.grid,
                                         self.config)

    def init_player(self) -> Player:
        """Create the player at the level's spawn tile.

        Place the player at the center of the tile given by
        ``level.spawn_point``, converted to integer pixel coordinates.

        Returns:
            A new ``Player`` positioned at the spawn tile center.
        """
        col, row = CellRole.PLAYER_SPAWN.value
        return Player(((col + 0.5) * TILE_PX,
                       (row + 0.5) * TILE_PX))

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
        ``Level`` for it and place the player at the spawnpoint.

        Returns:
            ``ScreenAction.WIN`` if ``current_level`` is at or beyond
            ``last_level``, otherwise ``ScreenAction.NONE``.
        """
        if self.current_level >= self.last_level:
            return ScreenAction.WIN
        self.current_level += 1
        self.level = Level(self.config, self.current_level)
        self.collectibles = Collectibles(self.level.grid, self.config)
        self.player.respawn(CellRole.PLAYER_SPAWN.value)
        return ScreenAction.NONE

    # ------------------------------------------------------------------
    # Update
    # ------------------------------------------------------------------
    def update(self, dt: float) -> ScreenAction:
        """Advance the level and the player, then check the game status.

        Updates the level state and moves the player for the elapsed
        time. If the player's death animation has just finished, one life
        is removed. The player respawns at the level's spawn point only if
        lives remain; otherwise the game is over.

        Args:
            dt: Time elapsed since the previous update (assumed to be in
                seconds).

        Returns:
            ``ScreenAction.GAME_OVER`` if the level time has run out or
            there are no lives left, otherwise ``ScreenAction.NONE``.
        """
        self.level.update(dt)
        self.player.update(dt, self.level)

        if self.player.finish_dead():
            self.lives -= 1
            if self.lives > 0:
                self.player.respawn(CellRole.PLAYER_SPAWN.value)

        if self.level.time_left <= 0 or self.lives <= 0:
            return ScreenAction.GAME_OVER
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
        self._draw_hub(surface)
        self._draw_player(surface)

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

    def _draw_hub(self, surface: pygame.Surface) -> None:
        """Draw the hub on the window"""
        self.hud_renderer.display_hud(surface, self.lives,
                                      self.fruits_collected,
                                      self.score, self.highscore,
                                      self.level.time_left,
                                      self.current_level, self.last_level)
