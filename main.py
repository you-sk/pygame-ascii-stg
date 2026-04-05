import os
import pygame

os.environ.setdefault("SDL_VIDEODRIVER", "x11")

from game.constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS, ROWS, COLOR_BG, COLOR_PLAYER_BULLET,
)
from game.renderer import Renderer
from game.background import Background
from game.player import Player, SHIP_H
from game.bullet import BulletManager
from game.enemy import EnemyManager
from game.collision import check_bullet_enemy


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("ASCII STG")
    clock = pygame.time.Clock()

    renderer = Renderer()
    background = Background()
    player = Player(col=4, row=ROWS // 2 - SHIP_H // 2)
    bullets = BulletManager()
    enemies = EnemyManager()

    frame_count = 0
    score = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        keys = pygame.key.get_pressed()
        player.update(keys)

        if player.wants_to_fire():
            bx, by = player.bullet_origin
            bullets.spawn(bx, by, color=COLOR_PLAYER_BULLET)

        bullets.update()
        enemies.update(frame_count)
        background.update(frame_count)

        score += check_bullet_enemy(bullets, enemies)

        # Draw
        screen.fill(COLOR_BG)
        background.draw(renderer, screen)
        enemies.draw(renderer, screen)
        player.draw(renderer, screen)
        bullets.draw(renderer, screen)

        # HUD
        score_text = f"SCORE: {score:06d}"
        for i, ch in enumerate(score_text):
            renderer.draw_char(screen, 1 + i, 0, ch, (200, 200, 200))

        pygame.display.flip()
        clock.tick(FPS)
        frame_count += 1

    pygame.quit()


if __name__ == "__main__":
    main()
