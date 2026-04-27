import pygame
import os

# 初始化Pygame
pygame.init()

# 确保目录存在
os.makedirs("assets/images", exist_ok=True)

# 定义颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
ORANGE = (255, 165, 0)
SKY_BLUE = (135, 206, 235)
DARK_BROWN = (101, 67, 33)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

def generate_player():
    """生成玩家角色（马里奥风格）"""
    width, height = 32, 48
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 帽子
    pygame.draw.rect(surface, RED, (4, 0, 24, 12))
    pygame.draw.rect(surface, RED, (8, 8, 16, 8))
    
    # 头部
    pygame.draw.rect(surface, ORANGE, (8, 12, 16, 12))
    
    # 眼睛
    pygame.draw.rect(surface, BLACK, (12, 14, 4, 4))
    pygame.draw.rect(surface, BLACK, (18, 14, 4, 4))
    
    # 胡子
    pygame.draw.rect(surface, BROWN, (8, 20, 16, 4))
    
    # 身体
    pygame.draw.rect(surface, RED, (8, 24, 16, 12))
    
    # 手臂
    pygame.draw.rect(surface, RED, (0, 24, 8, 8))
    pygame.draw.rect(surface, RED, (24, 24, 8, 8))
    pygame.draw.rect(surface, ORANGE, (0, 28, 8, 8))
    pygame.draw.rect(surface, ORANGE, (24, 28, 8, 8))
    
    # 腿
    pygame.draw.rect(surface, BLUE, (8, 36, 6, 12))
    pygame.draw.rect(surface, BLUE, (18, 36, 6, 12))
    
    # 鞋子
    pygame.draw.rect(surface, BROWN, (4, 44, 10, 4))
    pygame.draw.rect(surface, BROWN, (18, 44, 10, 4))
    
    pygame.image.save(surface, "assets/images/player.png")
    print("生成玩家角色: assets/images/player.png")

def generate_enemy():
    """生成敌人（蘑菇怪风格）"""
    width, height = 32, 32
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 头部（蘑菇帽）
    pygame.draw.rect(surface, RED, (0, 0, 32, 16))
    pygame.draw.rect(surface, WHITE, (4, 4, 8, 8))
    pygame.draw.rect(surface, WHITE, (20, 4, 8, 8))
    
    # 身体
    pygame.draw.rect(surface, ORANGE, (4, 12, 24, 16))
    
    # 眼睛
    pygame.draw.rect(surface, BLACK, (8, 16, 6, 6))
    pygame.draw.rect(surface, BLACK, (18, 16, 6, 6))
    pygame.draw.rect(surface, WHITE, (10, 18, 2, 2))
    pygame.draw.rect(surface, WHITE, (20, 18, 2, 2))
    
    # 脚
    pygame.draw.rect(surface, BLACK, (4, 28, 10, 4))
    pygame.draw.rect(surface, BLACK, (18, 28, 10, 4))
    
    pygame.image.save(surface, "assets/images/enemy.png")
    print("生成敌人: assets/images/enemy.png")

def generate_brick():
    """生成普通砖块"""
    width, height = 32, 32
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 砖块主体
    pygame.draw.rect(surface, ORANGE, (0, 0, 32, 32))
    
    # 砖块纹理
    pygame.draw.rect(surface, DARK_BROWN, (0, 15, 32, 2))
    pygame.draw.rect(surface, DARK_BROWN, (15, 0, 2, 32))
    
    # 砖块分割线
    pygame.draw.rect(surface, DARK_BROWN, (0, 0, 32, 1))
    pygame.draw.rect(surface, DARK_BROWN, (0, 0, 1, 32))
    pygame.draw.rect(surface, DARK_BROWN, (31, 0, 1, 32))
    pygame.draw.rect(surface, DARK_BROWN, (0, 31, 32, 1))
    
    pygame.image.save(surface, "assets/images/brick.png")
    print("生成普通砖块: assets/images/brick.png")

def generate_question_block():
    """生成问号砖块"""
    width, height = 32, 32
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 砖块主体
    pygame.draw.rect(surface, YELLOW, (0, 0, 32, 32))
    
    # 边框
    pygame.draw.rect(surface, BROWN, (0, 0, 32, 2))
    pygame.draw.rect(surface, BROWN, (0, 0, 2, 32))
    pygame.draw.rect(surface, BROWN, (30, 0, 2, 32))
    pygame.draw.rect(surface, BROWN, (0, 30, 32, 2))
    
    # 问号
    font = pygame.font.Font(None, 36)
    question = font.render("?", True, BROWN)
    surface.blit(question, (10, 4))
    
    pygame.image.save(surface, "assets/images/question_block.png")
    print("生成问号砖块: assets/images/question_block.png")

def generate_ground():
    """生成地面"""
    width, height = 32, 32
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 地面主体
    pygame.draw.rect(surface, BROWN, (0, 0, 32, 32))
    
    # 草地顶部
    pygame.draw.rect(surface, GREEN, (0, 0, 32, 8))
    
    # 纹理
    pygame.draw.rect(surface, DARK_BROWN, (0, 15, 32, 2))
    pygame.draw.rect(surface, DARK_BROWN, (15, 0, 2, 32))
    
    pygame.image.save(surface, "assets/images/ground.png")
    print("生成地面: assets/images/ground.png")

def generate_coin():
    """生成金币"""
    width, height = 24, 24
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 金币主体
    pygame.draw.circle(surface, YELLOW, (12, 12), 10)
    pygame.draw.circle(surface, ORANGE, (12, 12), 8)
    
    # 金币纹理
    pygame.draw.circle(surface, YELLOW, (12, 12), 6)
    pygame.draw.rect(surface, ORANGE, (11, 6, 2, 12))
    
    pygame.image.save(surface, "assets/images/coin.png")
    print("生成金币: assets/images/coin.png")

def generate_background():
    """生成背景"""
    width, height = 800, 480
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 天空
    pygame.draw.rect(surface, SKY_BLUE, (0, 0, width, height))
    
    # 云朵
    def draw_cloud(x, y, size):
        pygame.draw.ellipse(surface, WHITE, (x, y, size*2, size))
        pygame.draw.ellipse(surface, WHITE, (x-size//2, y+size//4, size*1.5, size*0.8))
        pygame.draw.ellipse(surface, WHITE, (x+size, y+size//4, size*1.5, size*0.8))
    
    draw_cloud(100, 50, 40)
    draw_cloud(300, 80, 35)
    draw_cloud(500, 40, 45)
    draw_cloud(700, 70, 38)
    
    # 远处的山丘
    pygame.draw.ellipse(surface, (100, 180, 100), (-50, 350, 300, 200))
    pygame.draw.ellipse(surface, (80, 160, 80), (200, 380, 300, 150))
    pygame.draw.ellipse(surface, (100, 180, 100), (500, 350, 400, 200))
    
    pygame.image.save(surface, "assets/images/background.png")
    print("生成背景: assets/images/background.png")

def generate_pit():
    """生成坑（死亡区域）"""
    width, height = 32, 32
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 黑色深渊
    pygame.draw.rect(surface, BLACK, (0, 0, 32, 32))
    
    # 坑的边缘
    pygame.draw.rect(surface, DARK_GRAY, (0, 0, 32, 4))
    pygame.draw.rect(surface, GRAY, (0, 0, 32, 2))
    
    pygame.image.save(surface, "assets/images/pit.png")
    print("生成坑: assets/images/pit.png")

def generate_flag():
    """生成终点旗杆"""
    width, height = 32, 200
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    
    # 旗杆
    pygame.draw.rect(surface, GRAY, (12, 0, 8, 200))
    
    # 旗帜
    pygame.draw.polygon(surface, GREEN, [(20, 10), (32, 30), (20, 50)])
    
    # 旗杆顶部
    pygame.draw.circle(surface, YELLOW, (16, 5), 8)
    
    pygame.image.save(surface, "assets/images/flag.png")
    print("生成终点旗杆: assets/images/flag.png")

def main():
    """主函数：生成所有素材"""
    print("开始生成游戏素材...")
    print("=" * 50)
    
    generate_player()
    generate_enemy()
    generate_brick()
    generate_question_block()
    generate_ground()
    generate_coin()
    generate_background()
    generate_pit()
    generate_flag()
    
    print("=" * 50)
    print("所有素材生成完成！")
    
    # 退出Pygame
    pygame.quit()

if __name__ == "__main__":
    main()
