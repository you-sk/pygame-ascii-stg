import pygame
from game.constants import (
    COLS, ROWS, PLAYER_SPEED, PLAYER_MOVE_INTERVAL, PLAYER_FIRE_INTERVAL, COLOR_PLAYER,
)
from game.renderer import Renderer

SHIP_ART = [
    "/-=>",
    "|##>",
    "|##>",
    "\\-=>",
]
SHIP_W = 4
SHIP_H = 4

# Hitbox: center 2x2 within the 4x4 ship
HITBOX_OFFSET_X = 1
HITBOX_OFFSET_Y = 1
HITBOX_W = 2
HITBOX_H = 2


class Player:
    def __init__(self, col: int, row: int):
        self.col = col
        self.row = row
        self.fire_cooldown = 0
        self.move_cooldown = 0

    @property
    def hitbox(self) -> tuple[int, int, int, int]:
        return (self.col + HITBOX_OFFSET_X, self.row + HITBOX_OFFSET_Y, HITBOX_W, HITBOX_H)

    @property
    def bullet_origin(self) -> tuple[int, int]:
        return (self.col + SHIP_W, self.row + SHIP_H // 2)

    def update(self, keys):
        self.move_cooldown -= 1
        self.fire_cooldown -= 1

        if self.move_cooldown <= 0:
            dx, dy = 0, 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = -PLAYER_SPEED
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = PLAYER_SPEED
            if keys[pygame.K_UP] or keys[pygame.K_w]:
                dy = -PLAYER_SPEED
            if keys[pygame.K_DOWN] or keys[pygame.K_s]:
                dy = PLAYER_SPEED

            if dx != 0 or dy != 0:
                self.col = max(0, min(COLS // 2, self.col + dx))
                self.row = max(0, min(ROWS - SHIP_H, self.row + dy))
                self.move_cooldown = PLAYER_MOVE_INTERVAL

    def wants_to_fire(self) -> bool:
        if self.fire_cooldown <= 0:
            self.fire_cooldown = PLAYER_FIRE_INTERVAL
            return True
        return False

    def draw(self, renderer: Renderer, surface):
        renderer.draw_text_block(surface, self.col, self.row, SHIP_ART, COLOR_PLAYER)
