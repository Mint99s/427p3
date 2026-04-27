# -*- coding: utf-8 -*-
"""
Super Mario 简化版游戏
使用 Python + Pygame 开发
实现基本玩法：移动、跳跃、顶砖、踩敌人、掉坑死亡、过关判定
"""

import pygame
import sys
import os

# 初始化Pygame
pygame.init()

# 导入游戏配置和模块
from src.config import *
from src.levels import Level


class Game:
    """游戏主类"""
    
    def __init__(self):
        """初始化游戏"""
        # 设置显示
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        
        # 时钟
        self.clock = pygame.time.Clock()
        
        # 字体
        self.font_large = pygame.font.Font(None, 64)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 32)
        
        # 游戏状态
        self.game_state = MENU
        self.current_level = 0
        self.level = None
        
        # 游戏数据
        self.total_coins = 0
        self.total_score = 0
        self.lives = 3
        
        # 运行标志
        self.running = True
        
    def run(self):
        """游戏主循环"""
        while self.running:
            # 处理事件
            self.handle_events()
            
            # 更新游戏状态
            self.update()
            
            # 绘制
            self.draw()
            
            # 控制帧率
            self.clock.tick(FPS)
            
        # 退出游戏
        pygame.quit()
        sys.exit()
        
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            # 退出事件
            if event.type == pygame.QUIT:
                self.running = False
                
            # 键盘按下事件
            elif event.type == pygame.KEYDOWN:
                # 菜单状态
                if self.game_state == MENU:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.start_game()
                        
                # 游戏结束状态
                elif self.game_state == GAME_OVER:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.restart_level()
                        
                # 关卡完成状态
                elif self.game_state == LEVEL_COMPLETE:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        self.next_level()
                        
                # 暂停状态
                elif self.game_state == PAUSED:
                    if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                        self.game_state = PLAYING
                        
                # 游戏中状态
                elif self.game_state == PLAYING:
                    if event.key == pygame.K_p or event.key == pygame.K_ESCAPE:
                        self.game_state = PAUSED
                        
    def update(self):
        """更新游戏状态"""
        if self.game_state == PLAYING and self.level:
            # 获取键盘状态
            keys = pygame.key.get_pressed()
            
            # 更新关卡
            self.level.update(keys)
            
            # 检查游戏结束
            if self.level.game_over:
                self.lives -= 1
                if self.lives <= 0:
                    self.game_state = GAME_OVER
                else:
                    self.restart_level()
                    
            # 检查关卡完成
            if self.level.completed:
                if self.level.player:
                    self.total_coins += self.level.player.coins
                    self.total_score += self.level.player.score
                self.game_state = LEVEL_COMPLETE
                
    def draw(self):
        """绘制游戏"""
        # 清屏
        self.screen.fill(SKY_BLUE)
        
        # 根据状态绘制
        if self.game_state == MENU:
            self.draw_menu()
        elif self.game_state == PLAYING or self.game_state == PAUSED:
            self.draw_game()
        elif self.game_state == GAME_OVER:
            self.draw_game_over()
        elif self.game_state == LEVEL_COMPLETE:
            self.draw_level_complete()
            
        # 更新显示
        pygame.display.flip()
        
    def draw_menu(self):
        """绘制菜单"""
        # 标题
        title = self.font_large.render("Super Mario", True, RED)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        self.screen.blit(title, title_rect)
        
        subtitle = self.font_medium.render("Simplified Version", True, WHITE)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 50))
        self.screen.blit(subtitle, subtitle_rect)
        
        # 控制说明
        controls = [
            "Arrow Keys / WASD - Move and Jump",
            "Space - Jump",
            "P / ESC - Pause",
            "",
            "Press ENTER or SPACE to Start"
        ]
        
        for i, text in enumerate(controls):
            text_surface = self.font_small.render(text, True, WHITE)
            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30 + i * 30))
            self.screen.blit(text_surface, text_rect)
            
    def draw_game(self):
        """绘制游戏画面"""
        if self.level:
            # 绘制关卡
            self.level.draw(self.screen)
            
            # 绘制UI
            self.draw_ui()
            
            # 如果暂停，绘制暂停提示
            if self.game_state == PAUSED:
                pause_overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
                pause_overlay.fill(BLACK)
                pause_overlay.set_alpha(128)
                self.screen.blit(pause_overlay, (0, 0))
                
                pause_text = self.font_large.render("PAUSED", True, WHITE)
                pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                self.screen.blit(pause_text, pause_rect)
                
                resume_text = self.font_small.render("Press P or ESC to Resume", True, WHITE)
                resume_rect = resume_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
                self.screen.blit(resume_text, resume_rect)
                
    def draw_ui(self):
        """绘制UI信息"""
        # 显示金币数
        if self.level and self.level.player:
            coins_text = self.font_small.render(f"Coins: {self.level.player.coins + self.total_coins}", True, WHITE)
        else:
            coins_text = self.font_small.render(f"Coins: {self.total_coins}", True, WHITE)
        self.screen.blit(coins_text, (10, 10))
        
        # 显示分数
        if self.level and self.level.player:
            score_text = self.font_small.render(f"Score: {self.level.player.score + self.total_score}", True, WHITE)
        else:
            score_text = self.font_small.render(f"Score: {self.total_score}", True, WHITE)
        self.screen.blit(score_text, (10, 40))
        
        # 显示生命值
        lives_text = self.font_small.render(f"Lives: {self.lives}", True, WHITE)
        self.screen.blit(lives_text, (SCREEN_WIDTH - 120, 10))
        
        # 显示关卡号
        level_text = self.font_small.render(f"Level {self.current_level + 1}", True, WHITE)
        self.screen.blit(level_text, (SCREEN_WIDTH // 2 - 50, 10))
        
    def draw_game_over(self):
        """绘制游戏结束界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(180)
        self.screen.blit(overlay, (0, 0))
        
        # 游戏结束文字
        game_over_text = self.font_large.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(game_over_text, game_over_rect)
        
        # 最终分数
        final_score = self.font_medium.render(f"Final Score: {self.total_score}", True, WHITE)
        final_score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(final_score, final_score_rect)
        
        # 提示文字
        restart_text = self.font_small.render("Press ENTER or SPACE to Retry", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70))
        self.screen.blit(restart_text, restart_rect)
        
    def draw_level_complete(self):
        """绘制关卡完成界面"""
        # 半透明覆盖层
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(BLACK)
        overlay.set_alpha(150)
        self.screen.blit(overlay, (0, 0))
        
        # 关卡完成文字
        complete_text = self.font_large.render("LEVEL COMPLETE!", True, GREEN)
        complete_rect = complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(complete_text, complete_rect)
        
        # 当前分数
        if self.level and self.level.player:
            level_score = self.font_medium.render(
                f"Level Score: {self.level.player.score}", True, WHITE
            )
        else:
            level_score = self.font_medium.render("Level Score: 0", True, WHITE)
        level_score_rect = level_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 10))
        self.screen.blit(level_score, level_score_rect)
        
        # 总分数
        total_text = self.font_medium.render(f"Total Score: {self.total_score}", True, YELLOW)
        total_rect = total_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(total_text, total_rect)
        
        # 提示文字
        next_text = self.font_small.render("Press ENTER or SPACE for Next Level", True, WHITE)
        next_rect = next_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 100))
        self.screen.blit(next_text, next_rect)
        
    def start_game(self):
        """开始游戏"""
        self.current_level = 0
        self.total_coins = 0
        self.total_score = 0
        self.lives = 3
        self.level = Level(self.current_level)
        self.game_state = PLAYING
        
    def restart_level(self):
        """重新开始当前关卡"""
        if self.lives <= 0:
            # 如果没有生命值了，回到菜单
            self.game_state = MENU
            self.total_coins = 0
            self.total_score = 0
            self.lives = 3
        else:
            # 重新开始关卡
            self.level = Level(self.current_level)
            self.game_state = PLAYING
            
    def next_level(self):
        """进入下一关"""
        if self.level and self.level.next_level():
            self.current_level = self.level.level_index
            self.game_state = PLAYING
        else:
            # 所有关卡完成，显示游戏结束或胜利
            self.game_state = GAME_OVER
            self.total_score += 1000  # 通关奖励
            
            
def main():
    """主函数"""
    print("=" * 50)
    print("Super Mario - Simplified Version")
    print("=" * 50)
    print("Controls:")
    print("  Arrow Keys / WASD - Move and Jump")
    print("  Space - Jump")
    print("  P / ESC - Pause")
    print("=" * 50)
    print("Starting game...")
    
    # 创建游戏实例并运行
    game = Game()
    game.run()
    

if __name__ == "__main__":
    main()
