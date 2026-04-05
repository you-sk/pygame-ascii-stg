from game.constants import PLAYER_LIVES


class GameState:
    def __init__(self):
        self.score = 0
        self.lives = PLAYER_LIVES
        self.game_over = False

    def add_score(self, points: int):
        self.score += points

    def lose_life(self) -> bool:
        """Returns True if still alive."""
        self.lives -= 1
        if self.lives <= 0:
            self.lives = 0
            self.game_over = True
            return False
        return True

    def reset(self):
        self.score = 0
        self.lives = PLAYER_LIVES
        self.game_over = False
