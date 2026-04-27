import pygame
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.config import *


class Block:
    """砖块基类"""
    
    def __init__(self, x, y, block_type="ground"):
        """
        初始化砖块
        block_type: "ground" - 地面砖块, "brick" - 普通砖块, "question" - 问号砖块
        """
        self.block_type = block_type
        
        # 根据类型加载不同的图片
        if block_type == "ground":
            self.image = pygame.image.load(GROUND_IMAGE).convert_alpha()
            self.breakable = False
            self.has_coin = False
        elif block_type == "brick":
            self.image = pygame.image.load(BRICK_IMAGE).convert_alpha()
            self.breakable = True
            self.has_coin = False
        elif block_type == "question":
            self.image = pygame.image.load(QUESTION_BLOCK_IMAGE).convert_alpha()
            self.breakable = False
            self.has_coin = True
        else:
            self.image = pygame.image.load(BRICK_IMAGE).convert_alpha()
            self.breakable = True
            self.has_coin = False
            
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 状态
        self.visible = True
        self.broken = False
        self.coin_popped = False
        
        # 被顶起的动画
        self.hit = False
        self.hit_timer = 0
        self.hit_height = 0
        self.max_hit_height = 8
        
    def update(self):
        """更新砖块状态"""
        if not self.visible:
            return
            
        # 被顶起的动画
        if self.hit:
            self.hit_timer += 1
            if self.hit_timer < 10:
                # 上升阶段
                self.hit_height = int(self.max_hit_height * (1 - (self.hit_timer / 10)))
            elif self.hit_timer < 20:
                # 下降阶段
                self.hit_height = int(self.max_hit_height * ((self.hit_timer - 10) / 10))
            else:
                # 动画结束
                self.hit = False
                self.hit_timer = 0
                self.hit_height = 0
                
    def hit_block(self):
        """被玩家顶起"""
        if self.hit or not self.visible:
            return
            
        self.hit = True
        self.hit_timer = 0
        
    def break_block(self):
        """破坏砖块"""
        if not self.breakable or self.broken:
            return
            
        self.broken = True
        self.visible = False
        
    def pop_coin(self):
        """弹出金币"""
        if not self.has_coin or self.coin_popped:
            return
            
        self.coin_popped = True
        # 问号砖块变成空砖块
        self.image = pygame.image.load(BRICK_IMAGE).convert_alpha()
        self.has_coin = False
        
    def draw(self, screen, camera_x):
        """绘制砖块"""
        if not self.visible:
            return
            
        # 被顶起时的高度偏移
        draw_y = self.rect.y - self.hit_height
        screen.blit(self.image, (self.rect.x - camera_x, draw_y))


class Pit:
    """坑类（死亡区域）"""
    
    def __init__(self, x, y, width, height):
        """初始化坑"""
        self.image = pygame.image.load(PIT_IMAGE).convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, TILE_SIZE))
        self.rect = pygame.Rect(x, y, width, height)
        self.width = width
        self.height = height
        
    def draw(self, screen, camera_x):
        """绘制坑"""
        # 绘制多个瓦片来填充整个坑
        tile_width = TILE_SIZE
        tile_height = TILE_SIZE
        
        # 水平方向
        x = self.rect.x
        while x < self.rect.x + self.width:
            # 垂直方向
            y = self.rect.y
            while y < self.rect.y + self.height:
                # 只绘制可见部分
                draw_width = min(tile_width, self.rect.x + self.width - x)
                draw_height = min(tile_height, self.rect.y + self.height - y)
                
                if draw_width < tile_width or draw_height < tile_height:
                    # 需要缩放
                    scaled_image = pygame.transform.scale(self.image, (draw_width, draw_height))
                    screen.blit(scaled_image, (x - camera_x, y))
                else:
                    screen.blit(self.image, (x - camera_x, y))
                    
                y += tile_height
            x += tile_width


class Flag:
    """终点旗杆类"""
    
    def __init__(self, x, y):
        """初始化终点旗杆"""
        self.image = pygame.image.load(FLAG_IMAGE).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 为了碰撞检测，只检测旗杆的柱子部分
        self.collision_rect = pygame.Rect(x + 12, y, 8, self.image.get_height())
        
    def update(self):
        """更新旗杆状态"""
        pass
        
    def draw(self, screen, camera_x):
        """绘制旗杆"""
        screen.blit(self.image, (self.rect.x - camera_x, self.rect.y))
