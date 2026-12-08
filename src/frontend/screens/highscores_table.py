# Built-in modules
from typing import NamedTuple

# Installed modules
import pygame

# Local modules
from ...backend import Highscores
from ..assets import AssetsLoader
from .screen import Screen, ScreenAction


class Row(NamedTuple):
    """One rendered highscore row.

    Attributes:
        rank: Rendered rank text, e.g. "1.".
        name: Rendered player name.
        score: Rendered score.
    """
    rank: pygame.Surface
    name: pygame.Surface
    score: pygame.Surface


class HighscoresTable(Screen):
    """Display highscore entries as rank, name and score rows.

    Show an empty-state message when there are no entries. Rows follow the
    order of ``highscores.table``.

    Attributes:
        empty_text: Pre-rendered message shown when there are no entries.
        rows: One ``(rank, name, score)`` tuple of rendered text per entry.
    """
    TITLE_TEXT = "HIGHSCORES"
    EMPTY_TEXT = "NO SCORES YET"

    # Rows
    ROW_HEIGHT = 40  # px between two rows
    COLUMNS = (0.15, 0.30, 0.65)  # x of rank, name, score; width fractions

    # ------------------------------------------------------------------
    # Setup
    # ------------------------------------------------------------------
    def __init__(self, assets: AssetsLoader,
                 highscores: Highscores) -> None:
        """Render the empty message and the rows once.

        Args:
            assets: Loader providing the fonts.
            highscores: Source of the entries to display.
        """
        super().__init__(assets)
        self.empty_text = self.text_font.render(self.EMPTY_TEXT, True,
                                                self.TEXT_COLOR)
        self.rows = self._build_rows(highscores)

    def _build_rows(self, highscores: Highscores) -> list[Row]:
        """Render each entry once as rank, name and score text.

        The rank is drawn in the regular text color, the name in the
        selected color and the score in the accent color.

        Args:
            highscores: Source of the entries to render.

        Returns:
            One ``(rank, name, score)`` tuple of rendered surfaces per
            entry, in table order. Ranks start at 1.
        """
        rows = []
        for rank, entry in enumerate(highscores.table, start=1):
            rank_text = self.text_font.render(f"{rank}.", True,
                                              self.TEXT_COLOR)
            name_text = self.text_font.render(entry.name, True,
                                              self.SELECTED_COLOR)
            score_text = self.text_font.render(str(entry.score), True,
                                               self.ACCENT_COLOR)
            rows.append(Row(rank_text, name_text, score_text))
        return rows

    # ------------------------------------------------------------------
    # Events
    # ------------------------------------------------------------------
    def handle_event(self, event: pygame.event.Event) -> ScreenAction:
        """Return BACK when Enter is pressed, NONE otherwise.

        Args:
            event: The pygame event to process.

        Returns:
            ``ScreenAction.BACK`` if Enter was pressed, otherwise
            ``ScreenAction.NONE``.
        """
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
            return ScreenAction.BACK
        return ScreenAction.NONE

    # ------------------------------------------------------------------
    # Draw
    # ------------------------------------------------------------------
    def draw(self, surface: pygame.Surface) -> None:
        """Draw the title, the rows or an empty message, and the back button.

        Args:
            surface: Surface to draw on.
        """
        title = self._draw_page_title(surface, self.TITLE_TEXT)

        if self.rows:
            self._draw_rows(surface, title.bottom + self.TITLE_GAP)
        else:
            width, height = surface.get_size()
            surface.blit(self.empty_text, self.empty_text.get_rect(
                center=(width // 2, height // 2)))
        self._draw_back_button(surface)

    def _draw_rows(self, surface: pygame.Surface, top: int) -> None:
        """Draw every row's rank, name and score in aligned columns.

        Column positions are fractions of the surface width (``COLUMNS``).
        Rows are spaced ``ROW_HEIGHT`` apart and centered vertically in
        their slot.

        Args:
            surface: Surface to draw on.
            top: Vertical position of the top of the first row.
        """
        width = surface.get_width()
        center_y = top + self.ROW_HEIGHT // 2

        for row in self.rows:
            for text, ratio in zip(row, self.COLUMNS):
                surface.blit(text, text.get_rect(
                    midleft=(int(width * ratio), center_y)))
            center_y += self.ROW_HEIGHT
