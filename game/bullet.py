from game.constants import COLS, BULLET_SPEED, COLOR_PLAYER_BULLET
from game.renderer import Renderer

BULLET_CHAR = "="


class Bullet:
    def __init__(self, col: int, row: int, dx: int, color: tuple, char: str = BULLET_CHAR):
        self.col = col
        self.row = row
        self.dx = dx
        self.color = color
        self.char = char
        self.alive = True

    def update(self):
        self.col += self.dx
        if self.col < 0 or self.col >= COLS:
            self.alive = False

    def draw(self, renderer: Renderer, surface):
        if 0 <= self.col < COLS:
            renderer.draw_char(surface, self.col, self.row, self.char, self.color)


class BulletManager:
    def __init__(self):
        self.bullets: list[Bullet] = []

    def spawn(self, col: int, row: int, dx: int = BULLET_SPEED,
              color: tuple = COLOR_PLAYER_BULLET, char: str = BULLET_CHAR):
        self.bullets.append(Bullet(col, row, dx, color, char))

    def update(self):
        for b in self.bullets:
            b.update()
        self.bullets = [b for b in self.bullets if b.alive]

    def draw(self, renderer: Renderer, surface):
        for b in self.bullets:
            b.draw(renderer, surface)
