import pygame
import sys
import os

# 添加项目根目录到Python路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

from src.config import *
from src.entities import Player, Enemy, Block, Pit, Flag, Coin
from src.levels.level_data import ALL_LEVELS


class Level:
    """关卡类"""
    
    def __init__(self, level_index=0):
        """初始化关卡"""
        self.level_index = level_index
        self.level_data = ALL_LEVELS[level_index]
        
        # 关卡尺寸
        self.width_tiles = self.level_data["width"]
        self.height_tiles = self.level_data["height"]
        self.width_pixels = self.width_tiles * TILE_SIZE
        self.height_pixels = self.height_tiles * TILE_SIZE
        
        # 游戏对象
        self.player = None
        self.blocks = []
        self.enemies = []
        self.coins = []
        self.pits = []
        self.flag = None
        
        # 相机
        self.camera_x = 0
        self.camera_y = 0
        
        # 游戏状态
        self.completed = False
        self.game_over = False
        
        # 加载关卡
        self.load_level()
        
    def load_level(self):
        """加载关卡数据"""
        level_map = self.level_data["map"]
        
        # 解析地图字符
        for row_idx, row in enumerate(level_map):
            for col_idx, char in enumerate(row):
                x = col_idx * TILE_SIZE
                y = row_idx * TILE_SIZE
                
                if char == 'P':
                    # 玩家
                    self.player = Player(x, y)
                elif char == 'G':
                    # 地面砖块
                    self.blocks.append(Block(x, y, "ground"))
                elif char == 'B':
                    # 普通砖块
                    self.blocks.append(Block(x, y, "brick"))
                elif char == '?':
                    # 问号砖块
                    self.blocks.append(Block(x, y, "question"))
                elif char == 'C':
                    # 金币
                    self.coins.append(Coin(x, y))
                elif char == '_':
                    # 坑
                    # 这里先标记位置，之后合并连续的坑
                    pass
                elif char == 'F':
                    # 终点旗杆
                    # 调整Y位置使旗杆底部在地面
                    flag_height = 200  # 假设旗杆图像高度
                    self.flag = Flag(x, y - flag_height + TILE_SIZE)
                    
        # 合并连续的坑
        self._merge_pits(level_map)
        
        # 添加额外配置的敌人
        if "enemies" in self.level_data:
            for enemy_config in self.level_data["enemies"]:
                x = enemy_config["x"] * TILE_SIZE
                y = enemy_config["y"] * TILE_SIZE
                patrol_left = enemy_config.get("patrol_left", x - 100) * TILE_SIZE
                patrol_right = enemy_config.get("patrol_right", x + 100) * TILE_SIZE
                self.enemies.append(Enemy(x, y, patrol_left, patrol_right))
                
        # 添加额外配置的金币
        if "coins" in self.level_data:
            for coin_config in self.level_data["coins"]:
                x = coin_config["x"] * TILE_SIZE
                y = coin_config["y"] * TILE_SIZE
                self.coins.append(Coin(x, y))
                
    def _merge_pits(self, level_map):
        """合并连续的坑区域"""
        # 首先找到所有坑的位置
        pit_positions = []
        for row_idx, row in enumerate(level_map):
            for col_idx, char in enumerate(row):
                if char == '_':
                    pit_positions.append((col_idx, row_idx))
                    
        # 按行和列排序
        pit_positions.sort(key=lambda pos: (pos[1], pos[0]))
        
        # 合并连续的坑
        if not pit_positions:
            return
            
        # 分组处理
        rows = {}
        for col, row in pit_positions:
            if row not in rows:
                rows[row] = []
            rows[row].append(col)
            
        # 现在找出垂直连续的坑
        # 简单起见，我们按行创建坑块
        for row, cols in rows.items():
            # 合并同一行中连续的列
            cols.sort()
            start_col = cols[0]
            prev_col = cols[0]
            
            for col in cols[1:]:
                if col == prev_col + 1:
                    prev_col = col
                else:
                    # 创建一个坑
                    x = start_col * TILE_SIZE
                    y = row * TILE_SIZE
                    width = (prev_col - start_col + 1) * TILE_SIZE
                    height = TILE_SIZE
                    self.pits.append(Pit(x, y, width, height))
                    start_col = col
                    prev_col = col
                    
            # 创建最后一个坑
            x = start_col * TILE_SIZE
            y = row * TILE_SIZE
            width = (prev_col - start_col + 1) * TILE_SIZE
            height = TILE_SIZE
            self.pits.append(Pit(x, y, width, height))
            
    def get_nearby_blocks(self, rect):
        """获取附近的砖块用于碰撞检测"""
        nearby_blocks = []
        
        # 扩展检测范围
        margin = TILE_SIZE * 2
        check_rect = pygame.Rect(
            rect.x - margin,
            rect.y - margin,
            rect.width + margin * 2,
            rect.height + margin * 2
        )
        
        # 只检查可见的砖块
        for block in self.blocks:
            if not block.visible:
                continue
                
            # 检查是否在检测范围内
            if check_rect.colliderect(block.rect):
                nearby_blocks.append(block)
                
        return nearby_blocks
        
    def update(self, keys=None):
        """更新关卡状态"""
        if self.completed or self.game_over:
            return
            
        # 更新玩家
        if self.player:
            # 处理输入（即使 keys 为 None 也调用，让 handle_input 自己处理）
            if keys is not None:
                self.player.handle_input(keys)
            self.player.update(self)
            
            # 检查玩家是否死亡
            if not self.player.alive:
                self.game_over = True
                return
                
            # 检查金币收集
            for coin in self.coins:
                if not coin.collected and self.player.rect.colliderect(coin.rect):
                    coin.collect()
                    self.player.collect_coin(coin)
                    
            # 检查敌人碰撞
            for enemy in self.enemies:
                if enemy.alive:
                    self.player.check_enemy_collision(enemy)
                    
            # 检查终点旗杆
            if self.flag and self.player.check_flag_collision(self.flag):
                self.completed = True
                return
                
        # 更新敌人
        for enemy in self.enemies:
            enemy.update(self)
            
        # 更新砖块
        for block in self.blocks:
            block.update()
            
        # 更新金币
        for coin in self.coins:
            coin.update()
            
        # 更新相机
        self.update_camera()
        
    def update_camera(self):
        """更新相机位置"""
        if not self.player:
            return
            
        # 相机跟随玩家（水平方向）
        target_x = self.player.rect.centerx - SCREEN_WIDTH // 2
        
        # 限制相机范围
        target_x = max(0, target_x)
        target_x = min(target_x, self.width_pixels - SCREEN_WIDTH)
        
        # 平滑移动
        self.camera_x += (target_x - self.camera_x) * 0.1
        
    def draw(self, screen):
        """绘制关卡"""
        # 绘制背景
        self.draw_background(screen)
        
        # 绘制砖块
        for block in self.blocks:
            if block.visible:
                block.draw(screen, self.camera_x)
                
        # 绘制坑
        for pit in self.pits:
            pit.draw(screen, self.camera_x)
            
        # 绘制金币
        for coin in self.coins:
            coin.draw(screen, self.camera_x)
            
        # 绘制敌人
        for enemy in self.enemies:
            enemy.draw(screen, self.camera_x)
            
        # 绘制终点旗杆
        if self.flag:
            self.flag.draw(screen, self.camera_x)
            
        # 绘制玩家
        if self.player:
            self.player.draw(screen, self.camera_x)
            
    def draw_background(self, screen):
        """绘制背景"""
        # 尝试加载背景图像
        try:
            background = pygame.image.load(BACKGROUND_IMAGE).convert()
            # 平铺背景
            for x in range(-1, 2):
                screen.blit(background, (x * background.get_width() - self.camera_x * 0.1, 0))
        except:
            # 如果加载失败，使用纯色背景
            screen.fill(SKY_BLUE)
            
    def restart(self):
        """重新开始关卡"""
        self.__init__(self.level_index)
        
    def next_level(self):
        """进入下一关"""
        next_index = self.level_index + 1
        if next_index < len(ALL_LEVELS):
            self.__init__(next_index)
            return True
        return False
