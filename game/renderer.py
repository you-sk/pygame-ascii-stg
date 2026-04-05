import pygame
from game.constants import CELL_SIZE, FONT_SIZE, GLYPH_OFFSET_X


class Renderer:
    def __init__(self):
        pygame.font.init()
        self.font = pygame.font.SysFont("dejavusansmono", FONT_SIZE)
        self._cache: dict[tuple[str, tuple], pygame.Surface] = {}

    def _get_surface(self, char: str, color: tuple) -> pygame.Surface:
        key = (char, color)
        if key not in self._cache:
            self._cache[key] = self.font.render(char, True, color)
        return self._cache[key]

    def draw_char(self, surface: pygame.Surface, col: int, row: int, char: str, color: tuple):
        surf = self._get_surface(char, color)
        x = col * CELL_SIZE + GLYPH_OFFSET_X
        y = row * CELL_SIZE
        surface.blit(surf, (x, y))

    def draw_text_block(self, surface: pygame.Surface, col: int, row: int, lines: list[str], color: tuple):
        for dy, line in enumerate(lines):
            for dx, char in enumerate(line):
                if char != ' ':
                    self.draw_char(surface, col + dx, row + dy, char, color)
