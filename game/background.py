import random
from game.constants import COLS, ROWS, SCROLL_INTERVAL, STAR_COUNT, COLOR_STAR, COLOR_STAR_BRIGHT
from game.renderer import Renderer


class Background:
    def __init__(self):
        self.stars: list[list[int, int, str, tuple]] = []
        for _ in range(STAR_COUNT):
            self._spawn_star(random.randint(0, COLS - 1))

    def _spawn_star(self, col: int):
        row = random.randint(0, ROWS - 1)
        if random.random() < 0.3:
            char, color = '*', COLOR_STAR_BRIGHT
        else:
            char, color = '.', COLOR_STAR
        self.stars.append([col, row, char, color])

    def update(self, frame_count: int):
        if frame_count % SCROLL_INTERVAL != 0:
            return
        for star in self.stars:
            star[0] -= 1
        self.stars = [s for s in self.stars if s[0] >= 0]
        if random.random() < 0.6:
            self._spawn_star(COLS - 1)

    def draw(self, renderer: Renderer, surface):
        for col, row, char, color in self.stars:
            renderer.draw_char(surface, col, row, char, color)
