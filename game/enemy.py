import random
from game.constants import (
    COLS, ROWS, ENEMY_SPEED, ENEMY_MOVE_INTERVAL, ENEMY_SPAWN_INTERVAL, COLOR_ENEMY,
)
from game.renderer import Renderer

ENEMY_ART_3x3 = [
    "<##",
    "<OO",
    "<##",
]

ENEMY_ART_4x4 = [
    "<=-\\",
    "<##|",
    "<##|",
    "<=-/",
]

ENEMY_TYPES = [
    {"art": ENEMY_ART_3x3, "w": 3, "h": 3, "hp": 1},
    {"art": ENEMY_ART_4x4, "w": 4, "h": 4, "hp": 2},
]


class Enemy:
    def __init__(self, col: int, row: int, etype: dict):
        self.col = col
        self.row = row
        self.art = etype["art"]
        self.w = etype["w"]
        self.h = etype["h"]
        self.hp = etype["hp"]
        self.alive = True
        self.move_cooldown = 0

    @property
    def rect(self) -> tuple[int, int, int, int]:
        return (self.col, self.row, self.w, self.h)

    def update(self):
        self.move_cooldown -= 1
        if self.move_cooldown <= 0:
            self.col -= ENEMY_SPEED
            self.move_cooldown = ENEMY_MOVE_INTERVAL
        if self.col + self.w < 0:
            self.alive = False

    def take_damage(self, dmg: int = 1):
        self.hp -= dmg
        if self.hp <= 0:
            self.alive = False

    def draw(self, renderer: Renderer, surface):
        renderer.draw_text_block(surface, self.col, self.row, self.art, COLOR_ENEMY)


class Explosion:
    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row
        self.timer = 8

    @property
    def alive(self) -> bool:
        return self.timer > 0

    def update(self):
        self.timer -= 1

    def draw(self, renderer: Renderer, surface):
        from game.constants import COLOR_EXPLOSION
        chars = "*#@" if self.timer > 4 else "*.+"
        char = chars[self.timer % len(chars)]
        renderer.draw_char(surface, self.col, self.row, char, COLOR_EXPLOSION)


class EnemyManager:
    def __init__(self):
        self.enemies: list[Enemy] = []
        self.explosions: list[Explosion] = []
        self.spawn_cooldown = ENEMY_SPAWN_INTERVAL

    def update(self, frame_count: int):
        self.spawn_cooldown -= 1
        if self.spawn_cooldown <= 0:
            self._spawn()
            self.spawn_cooldown = ENEMY_SPAWN_INTERVAL

        for e in self.enemies:
            e.update()
        self.enemies = [e for e in self.enemies if e.alive]

        for ex in self.explosions:
            ex.update()
        self.explosions = [ex for ex in self.explosions if ex.alive]

    def _spawn(self):
        etype = random.choice(ENEMY_TYPES)
        row = random.randint(1, ROWS - etype["h"] - 1)
        self.enemies.append(Enemy(COLS - 1, row, etype))

    def add_explosion(self, col: int, row: int):
        self.explosions.append(Explosion(col, row))

    def draw(self, renderer: Renderer, surface):
        for e in self.enemies:
            e.draw(renderer, surface)
        for ex in self.explosions:
            ex.draw(renderer, surface)
