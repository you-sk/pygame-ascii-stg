# Grid
COLS = 120
ROWS = 40
CELL_SIZE = 16
WINDOW_WIDTH = COLS * CELL_SIZE   # 1920
WINDOW_HEIGHT = ROWS * CELL_SIZE  # 640
FPS = 60

# Player
PLAYER_SPEED = 1              # cells per move
PLAYER_MOVE_INTERVAL = 5      # frames between moves
PLAYER_FIRE_INTERVAL = 8      # frames between auto-fire shots

# Bullets
BULLET_SPEED = 2              # cells per frame

# Enemies
ENEMY_SPEED = 1               # cells per move
ENEMY_MOVE_INTERVAL = 8       # frames between moves
ENEMY_SPAWN_INTERVAL = 45     # frames between spawns

# Background
SCROLL_SPEED = 1              # cells per scroll tick
SCROLL_INTERVAL = 3           # frames between scroll ticks
STAR_COUNT = 80               # number of background stars

# Rendering
FONT_SIZE = 13                # yields ~8px wide glyph, centered in 16px cell
GLYPH_WIDTH = 8
GLYPH_OFFSET_X = (CELL_SIZE - GLYPH_WIDTH) // 2  # 4

# Colors (R, G, B)
COLOR_BG = (0, 0, 0)
COLOR_PLAYER = (0, 255, 0)
COLOR_PLAYER_BULLET = (255, 255, 0)
COLOR_ENEMY = (255, 60, 60)
COLOR_ENEMY_HIT = (255, 255, 255)
COLOR_STAR = (80, 80, 80)
COLOR_STAR_BRIGHT = (160, 160, 160)
COLOR_EXPLOSION = (255, 180, 0)
COLOR_HUD = (200, 200, 200)

# Player state
PLAYER_LIVES = 3
PLAYER_INVINCIBLE_FRAMES = 90    # 1.5 seconds at 60FPS
PLAYER_BLINK_INTERVAL = 6        # blink every N frames during invincibility
