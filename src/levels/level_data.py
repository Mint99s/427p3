"""
关卡数据定义
使用字符映射来表示关卡布局:
    P - 玩家起始位置
    E - 敌人
    G - 地面砖块
    B - 普通砖块（可破坏）
    ? - 问号砖块
    C - 金币
    _ - 坑（死亡区域）
    F - 终点旗杆
    (空格) - 空白区域
"""

# 关卡1 - 入门关卡
LEVEL_1 = {
    "name": "Level 1 - Introduction",
    "width": 50,  # 宽度（瓦片数）
    "height": 15,  # 高度（瓦片数）
    "map": [
        "                                              ",
        "                                              ",
        "                                              ",
        "                                              ",
        "                                              ",
        "                                              ",
        "                                              ",
        "                                              ",
        "         ?    ?                                ",
        "         G    G    B    B    ?                ",
        "                       C    C                  ",
        "P                      G    G          E    F ",
        "GGGGGGGGGGGGGGGGGG__GGGGGGGGGG__GGGGGGGGGGGGGG",
        "GGGGGGGGGGGGGGGGGG__GGGGGGGGGG__GGGGGGGGGGGGGG",
        "GGGGGGGGGGGGGGGGGG__GGGGGGGGGG__GGGGGGGGGGGGGG",
    ],
    "enemies": [
        {"x": 30, "y": 11, "patrol_left": 25, "patrol_right": 35},
        {"x": 40, "y": 11, "patrol_left": 38, "patrol_right": 43},
    ],
    "coins": [
        {"x": 12, "y": 8},
        {"x": 18, "y": 8},
        {"x": 25, "y": 6},
    ],
}

# 关卡2 - 进阶关卡
LEVEL_2 = {
    "name": "Level 2 - Advanced",
    "width": 60,
    "height": 15,
    "map": [
        "                                                              ",
        "                                                              ",
        "                                                              ",
        "                                                              ",
        "                    ?                                         ",
        "                    G          ?    ?                         ",
        "                               G    G                         ",
        "                                              ?                ",
        "    ?                B    B    B    B          G              ",
        "    G       C        G    G    G    G                         ",
        "            C                                             C   ",
        "P           G   E          E          E           E    E  F  ",
        "GGGGGGGGGGGGGGGGG___GGGGGGGG___GGGGGGGG___GGGGGGGGGGGGGGGGGG",
        "GGGGGGGGGGGGGGGGG___GGGGGGGG___GGGGGGGG___GGGGGGGGGGGGGGGGGG",
        "GGGGGGGGGGGGGGGGG___GGGGGGGG___GGGGGGGG___GGGGGGGGGGGGGGGGGG",
    ],
    "enemies": [
        {"x": 12, "y": 11, "patrol_left": 10, "patrol_right": 18},
        {"x": 25, "y": 11, "patrol_left": 22, "patrol_right": 30},
        {"x": 38, "y": 11, "patrol_left": 35, "patrol_right": 42},
        {"x": 50, "y": 11, "patrol_left": 45, "patrol_right": 55},
    ],
    "coins": [
        {"x": 8, "y": 5},
        {"x": 20, "y": 7},
        {"x": 30, "y": 5},
        {"x": 45, "y": 6},
    ],
}

# 关卡3 - 困难关卡
LEVEL_3 = {
    "name": "Level 3 - Challenge",
    "width": 70,
    "height": 15,
    "map": [
        "                                                                      ",
        "                                                                      ",
        "                                                                      ",
        "                    ?          ?                                      ",
        "                    G          G                    ?                 ",
        "                                      ?              G                 ",
        "                                      G                                ",
        "                                                             ?         ",
        "    ?      ?      ?      ?      ?      ?      ?      ?      G       ",
        "    G      G      G      G      G      G      G      G              C",
        "                                                            E       C  ",
        "P                    E           E           E           E        F  ",
        "GGGGGGGGGGGGGG___GGGGGGG___GGGGGGG___GGGGGGG___GGGGGGG___GGGGGGGGGG",
        "GGGGGGGGGGGGGG___GGGGGGG___GGGGGGG___GGGGGGG___GGGGGGG___GGGGGGGGGG",
        "GGGGGGGGGGGGGG___GGGGGGG___GGGGGGG___GGGGGGG___GGGGGGG___GGGGGGGGGG",
    ],
    "enemies": [
        {"x": 15, "y": 11, "patrol_left": 12, "patrol_right": 20},
        {"x": 28, "y": 11, "patrol_left": 25, "patrol_right": 32},
        {"x": 41, "y": 11, "patrol_left": 38, "patrol_right": 45},
        {"x": 54, "y": 11, "patrol_left": 50, "patrol_right": 58},
        {"x": 60, "y": 9, "patrol_left": 58, "patrol_right": 63},
    ],
    "coins": [
        {"x": 10, "y": 5},
        {"x": 25, "y": 5},
        {"x": 40, "y": 6},
        {"x": 55, "y": 8},
    ],
}

# 所有关卡列表
ALL_LEVELS = [LEVEL_1, LEVEL_2, LEVEL_3]
