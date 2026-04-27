import pygame
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.config import *


class Player:
    """玩家角色类"""
    
    def __init__(self, x, y):
        """初始化玩家"""
        self.image = pygame.image.load(PLAYER_IMAGE).convert_alpha()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 速度
        self.vel_x = 0
        self.vel_y = 0
        
        # 状态
        self.on_ground = False
        self.facing_right = True
        self.alive = True
        self.invincible = False
        self.invincible_timer = 0
        
        # 金币收集
        self.coins = 0
        self.score = 0
        
    def handle_input(self, keys):
        """处理键盘输入"""
        if not self.alive:
            return
            
        # 左右移动
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vel_x = -PLAYER_SPEED
            self.facing_right = False
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vel_x = PLAYER_SPEED
            self.facing_right = True
        else:
            self.vel_x = 0
            
        # 跳跃
        if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and self.on_ground:
            self.vel_y = -PLAYER_JUMP_POWER
            self.on_ground = False
            
    def update(self, level):
        """更新玩家状态"""
        if not self.alive:
            return
            
        # 应用重力
        self.vel_y += GRAVITY
        
        # 更新水平位置
        self.rect.x += self.vel_x
        self.check_horizontal_collision(level)
        
        # 更新垂直位置
        self.rect.y += self.vel_y
        self.check_vertical_collision(level)
        
        # 检查是否掉出屏幕
        if self.rect.y > SCREEN_HEIGHT:
            self.die()
            
        # 无敌时间
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
                
    def check_horizontal_collision(self, level):
        """检查水平方向碰撞"""
        blocks = level.get_nearby_blocks(self.rect)
        
        for block in blocks:
            if self.rect.colliderect(block.rect):
                # 计算重叠量来区分水平碰撞和垂直碰撞
                overlap_left = self.rect.right - block.rect.left
                overlap_right = block.rect.right - self.rect.left
                overlap_top = self.rect.bottom - block.rect.top
                overlap_bottom = block.rect.bottom - self.rect.top
                
                # 找到最小的重叠量
                min_overlap_x = min(overlap_left, overlap_right)
                min_overlap_y = min(overlap_top, overlap_bottom)
                
                # 如果水平重叠小于垂直重叠，说明是水平碰撞
                if min_overlap_x < min_overlap_y:
                    if self.vel_x > 0:  # 向右移动，撞到左侧
                        self.rect.right = block.rect.left
                    elif self.vel_x < 0:  # 向左移动，撞到右侧
                        self.rect.left = block.rect.right
                    
    def check_vertical_collision(self, level):
        """检查垂直方向碰撞"""
        blocks = level.get_nearby_blocks(self.rect)
        
        # 重置地面状态
        self.on_ground = False
        
        for block in blocks:
            if self.rect.colliderect(block.rect):
                # 计算重叠量
                overlap_top = self.rect.bottom - block.rect.top
                overlap_bottom = block.rect.bottom - self.rect.top
                
                # 判断碰撞方向
                if self.vel_y >= 0 and overlap_top < overlap_bottom:
                    # 向下移动或静止，撞到顶部
                    self.rect.bottom = block.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0 and overlap_bottom < overlap_top:
                    # 向上移动，撞到底部（顶砖块）
                    self.rect.top = block.rect.bottom
                    self.vel_y = 0
                    self.hit_block(block)
                    
        # 检查坑的碰撞
        for pit in level.pits:
            if self.rect.colliderect(pit.rect):
                # 只有当玩家整个身体都在坑中时才死亡
                if self.rect.bottom > pit.rect.bottom - 10:
                    self.die()
                    
    def hit_block(self, block):
        """顶砖块"""
        if block.breakable:
            # 可破坏砖块
            block.break_block()
        elif block.has_coin:
            # 问号砖块，弹出金币
            block.pop_coin()
            self.coins += 1
            self.score += 100
            
    def collect_coin(self, coin):
        """收集金币"""
        self.coins += 1
        self.score += 100
        
    def check_enemy_collision(self, enemy):
        """检查与敌人的碰撞"""
        if not self.alive or self.invincible:
            return
            
        if self.rect.colliderect(enemy.rect):
            # 从上方踩敌人
            if self.vel_y > 0 and self.rect.bottom < enemy.rect.centery:
                enemy.die()
                self.vel_y = -PLAYER_JUMP_POWER * 0.7  # 踩敌人后小跳
                self.score += 200
            else:
                # 从其他方向撞到敌人，死亡
                self.die()
                
    def check_flag_collision(self, flag):
        """检查与终点旗杆的碰撞"""
        if not self.alive:
            return False
            
        return self.rect.colliderect(flag.rect)
        
    def die(self):
        """玩家死亡"""
        self.alive = False
        self.vel_y = -PLAYER_JUMP_POWER
        
    def draw(self, screen, camera_x):
        """绘制玩家"""
        # 无敌状态闪烁
        if self.invincible and pygame.time.get_ticks() % 200 < 100:
            return
            
        # 翻转图像如果面向左边
        if not self.facing_right:
            flipped_image = pygame.transform.flip(self.image, True, False)
            screen.blit(flipped_image, (self.rect.x - camera_x, self.rect.y))
        else:
            screen.blit(self.image, (self.rect.x - camera_x, self.rect.y))
