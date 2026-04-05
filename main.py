import os
import pygame

os.environ.setdefault("SDL_VIDEODRIVER", "x11")

from game.constants import (
    COLS, WINDOW_WIDTH, WINDOW_HEIGHT, FPS, ROWS, COLOR_BG,
    COLOR_PLAYER_BULLET, COLOR_HUD,
)
from game.renderer import Renderer
from game.background import Background
from game.player import Player, SHIP_H
from game.bullet import BulletManager
from game.enemy import EnemyManager
from game.game_state import GameState
from game.collision import check_bullet_enemy, check_enemy_player

GAMEOVER_ART = [
    " ####   ###  #   # #####  ####  #   # ##### #### ",
    "#      #   # ## ## #      #   # #   # #     #   #",
    "#  ##  ##### # # # ###    #   # #   # ###   #### ",
    "#   #  #   # #   # #      #   #  # #  #     #  # ",
    " ####  #   # #   # #####  ####    #   ##### #   #",
]


def _new_game(renderer: Renderer):
    background = Background()
    player = Player(col=4, row=ROWS // 2 - SHIP_H // 2)
    bullets = BulletManager()
    enemies = EnemyManager()
    state = GameState()
    return background, player, bullets, enemies, state


def _draw_hud(renderer: Renderer, surface, state: GameState):
    score_text = f"SCORE: {state.score:06d}"
    for i, ch in enumerate(score_text):
        renderer.draw_char(surface, 1 + i, 0, ch, COLOR_HUD)

    lives_text = f"LIVES: {'A ' * state.lives}"
    start_col = COLS - len(lives_text) - 1
    for i, ch in enumerate(lives_text):
        renderer.draw_char(surface, start_col + i, 0, ch, COLOR_HUD)


def _draw_gameover(renderer: Renderer, surface):
    art_w = len(GAMEOVER_ART[0])
    art_h = len(GAMEOVER_ART)
    start_col = (COLS - art_w) // 2
    start_row = (ROWS - art_h) // 2 - 2
    renderer.draw_text_block(surface, start_col, start_row, GAMEOVER_ART, (255, 60, 60))

    msg = "PRESS [R] TO RESTART"
    msg_col = (COLS - len(msg)) // 2
    msg_row = start_row + art_h + 2
    for i, ch in enumerate(msg):
        renderer.draw_char(surface, msg_col + i, msg_row, ch, COLOR_HUD)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("ASCII STG")
    clock = pygame.time.Clock()

    renderer = Renderer()
    background, player, bullets, enemies, state = _new_game(renderer)

    frame_count = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r and state.game_over:
                    background, player, bullets, enemies, state = _new_game(renderer)
                    frame_count = 0

        keys = pygame.key.get_pressed()

        if not state.game_over:
            player.update(keys)

            if player.wants_to_fire():
                bx, by = player.bullet_origin
                bullets.spawn(bx, by, color=COLOR_PLAYER_BULLET)

            bullets.update()
            enemies.update(frame_count)
            background.update(frame_count)

            state.add_score(check_bullet_enemy(bullets, enemies))

            if not player.is_invincible and check_enemy_player(enemies, player):
                alive = state.lose_life()
                if alive:
                    player.respawn()
                else:
                    player.hit()

        # Draw
        screen.fill(COLOR_BG)
        background.draw(renderer, screen)
        enemies.draw(renderer, screen)
        player.draw(renderer, screen)
        bullets.draw(renderer, screen)
        _draw_hud(renderer, surface=screen, state=state)

        if state.game_over:
            _draw_gameover(renderer, screen)

        pygame.display.flip()
        clock.tick(FPS)
        frame_count += 1

    pygame.quit()


if __name__ == "__main__":
    main()
