from game.bullet import BulletManager
from game.enemy import EnemyManager
from game.player import Player, HITBOX_W, HITBOX_H


def _aabb_overlap(ax: int, ay: int, aw: int, ah: int,
                  bx: int, by: int, bw: int, bh: int) -> bool:
    return ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by


def check_bullet_enemy(bullets: BulletManager, enemies: EnemyManager) -> int:
    """Returns number of kills."""
    kills = 0
    for b in bullets.bullets:
        if not b.alive:
            continue
        for e in enemies.enemies:
            if not e.alive:
                continue
            ex, ey, ew, eh = e.rect
            if _aabb_overlap(b.col, b.row, 1, 1, ex, ey, ew, eh):
                b.alive = False
                e.take_damage()
                if not e.alive:
                    enemies.add_explosion(ex + ew // 2, ey + eh // 2)
                    kills += 1
                break
    return kills


def check_enemy_player(enemies: EnemyManager, player: Player) -> bool:
    """Returns True if player is hit."""
    px, py, pw, ph = player.hitbox
    for e in enemies.enemies:
        if not e.alive:
            continue
        ex, ey, ew, eh = e.rect
        if _aabb_overlap(px, py, pw, ph, ex, ey, ew, eh):
            return True
    return False
