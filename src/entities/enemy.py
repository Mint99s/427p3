import pygame
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.config import *


class Enemy:
    """敌人类"""
    
    def __init__(self, x, y, patrol_left=None, patrol_right=None):
        """初始化敌人"""
        self.image = pygame.image.load(ENEMY_IMAGE).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 速度
        self.vel_x = ENEMY_SPEED
        self.vel_y = 0
        
        # 状态
        self.alive = True
        self.facing_right = True
        
        # 巡逻范围
        self.patrol_left = patrol_left if patrol_left is not None else x - 100
        self.patrol_right = patrol_right if patrol_right is not None else x + 100
        
        # 死亡动画
        self.death_timer = 0
        self.death_duration = 60
        
    def update(self, level):
        """更新敌人状态"""
        if not self.alive:
            self.death_timer += 1
            return
            
        # 应用重力
        self.vel_y += GRAVITY
        
        # 更新水平位置
        self.rect.x += self.vel_x
        self.check_horizontal_collision(level)
        
        # 更新垂直位置
        self.rect.y += self.vel_y
        self.check_vertical_collision(level)
        
        # 巡逻逻辑
        if self.rect.x <= self.patrol_left or self.rect.x >= self.patrol_right:
            self.vel_x = -self.vel_x
            self.facing_right = not self.facing_right
            
        # 检查是否掉出屏幕
        if self.rect.y > SCREEN_HEIGHT:
            self.alive = False
            
    def check_horizontal_collision(self, level):
        """检查水平方向碰撞"""
        blocks = level.get_nearby_blocks(self.rect)
        
        for block in blocks:
            if self.rect.colliderect(block.rect):
                if self.vel_x > 0:  # 向右移动，撞到左侧
                    self.rect.right = block.rect.left
                    self.vel_x = -self.vel_x
                    self.facing_right = False
                elif self.vel_x < 0:  # 向左移动，撞到右侧
                    self.rect.left = block.rect.right
                    self.vel_x = -self.vel_x
                    self.facing_right = True
                    
    def check_vertical_collision(self, level):
        """检查垂直方向碰撞"""
        blocks = level.get_nearby_blocks(self.rect)
        
        for block in blocks:
            if self.rect.colliderect(block.rect):
                if self.vel_y > 0:  # 向下移动，撞到顶部
                    self.rect.bottom = block.rect.top
                    self.vel_y = 0
                elif self.vel_y < 0:  # 向上移动，撞到底部
                    self.rect.top = block.rect.bottom
                    self.vel_y = 0
                    
    def die(self):
        """敌人死亡"""
        self.alive = False
        self.death_timer = 0
        
    def draw(self, screen, camera_x):
        """绘制敌人"""
        if not self.alive:
            # 死亡动画：压扁效果
            if self.death_timer < self.death_duration:
                # 逐渐压扁
                squash_ratio = 1 - (self.death_timer / self.death_duration) * 0.5
                squashed_image = pygame.transform.scale(
                    self.image, 
                    (self.image.get_width(), int(self.image.get_height() * squash_ratio))
                )
                # 调整位置使其看起来像被踩扁
                y_offset = self.image.get_height() - squashed_image.get_height()
                screen.blit(squashed_image, (self.rect.x - camera_x, self.rect.y + y_offset))
            return
            
        # 翻转图像如果面向左边
        if not self.facing_right:
            flipped_image = pygame.transform.flip(self.image, True, False)
            screen.blit(flipped_image, (self.rect.x - camera_x, self.rect.y))
        else:
            screen.blit(self.image, (self.rect.x - camera_x, self.rect.y))
