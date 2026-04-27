import pygame
import sys
import os
import math

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.config import *


class Coin:
    """金币类"""
    
    def __init__(self, x, y, from_block=False):
        """初始化金币"""
        self.image = pygame.image.load(COIN_IMAGE).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 状态
        self.collected = False
        self.from_block = from_block  # 是否来自砖块弹出
        
        # 弹出动画（如果来自砖块）
        if from_block:
            self.popping = True
            self.pop_timer = 0
            self.pop_duration = 30
            self.pop_height = 50
            self.original_y = y
        else:
            self.popping = False
            self.pop_timer = 0
            self.pop_duration = 0
            self.pop_height = 0
            self.original_y = y
            
        # 动画效果
        self.float_offset = 0
        self.float_speed = 0.05
        self.float_time = 0
        self.max_float_offset = 3
        
    def update(self):
        """更新金币状态"""
        if self.collected:
            return
            
        # 弹出动画
        if self.popping:
            self.pop_timer += 1
            if self.pop_timer < self.pop_duration:
                # 上升阶段（使用抛物线运动）
                progress = self.pop_timer / self.pop_duration
                height = self.pop_height * (1 - (progress - 0.5) ** 2 * 4)
                self.rect.y = self.original_y - height
            else:
                # 弹出结束
                self.popping = False
                self.rect.y = self.original_y
                
        # 浮动动画
        self.float_time += self.float_speed
        self.float_offset = int(self.max_float_offset * abs(math.sin(self.float_time)))
        
    def collect(self):
        """收集金币"""
        if self.collected:
            return
            
        self.collected = True
        
    def draw(self, screen, camera_x):
        """绘制金币"""
        if self.collected:
            return
            
        # 应用浮动偏移
        draw_y = self.rect.y - self.float_offset
        screen.blit(self.image, (self.rect.x - camera_x, draw_y))
