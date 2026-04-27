# 游戏配置文件

# 屏幕设置
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 480
FPS = 60
TITLE = "Super Mario - Simplified Version"

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
SKY_BLUE = (135, 206, 235)

# 瓦片大小
TILE_SIZE = 32

# 玩家设置
PLAYER_SPEED = 5
PLAYER_JUMP_POWER = 15
GRAVITY = 0.8

# 敌人设置
ENEMY_SPEED = 2

# 游戏状态
MENU = 0
PLAYING = 1
PAUSED = 2
GAME_OVER = 3
LEVEL_COMPLETE = 4

# 素材路径
ASSETS_DIR = "assets/images"
BACKGROUND_IMAGE = f"{ASSETS_DIR}/background.png"
PLAYER_IMAGE = f"{ASSETS_DIR}/player.png"
ENEMY_IMAGE = f"{ASSETS_DIR}/enemy.png"
BRICK_IMAGE = f"{ASSETS_DIR}/brick.png"
QUESTION_BLOCK_IMAGE = f"{ASSETS_DIR}/question_block.png"
GROUND_IMAGE = f"{ASSETS_DIR}/ground.png"
COIN_IMAGE = f"{ASSETS_DIR}/coin.png"
PIT_IMAGE = f"{ASSETS_DIR}/pit.png"
FLAG_IMAGE = f"{ASSETS_DIR}/flag.png"
