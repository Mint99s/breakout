# -*- coding: utf-8 -*-
import sys
import os

if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

import pygame

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
PINK = (255, 192, 203)
GRAY = (128, 128, 128)
DARK_BLUE = (0, 0, 139)
LIGHT_BLUE = (173, 216, 230)

PADDLE_WIDTH = 100
PADDLE_HEIGHT = 20
PADDLE_SPEED = 8

BALL_RADIUS = 10
BALL_SPEED_X = 4
BALL_SPEED_Y = -4

BRICK_WIDTH = 70
BRICK_HEIGHT = 30
BRICK_ROWS = 5
BRICK_COLS = 10
BRICK_PADDING = 5
BRICK_OFFSET_TOP = 60
BRICK_OFFSET_LEFT = 30

POWERUP_SIZE = 20
POWERUP_SPEED = 2
POWERUP_TYPES = ['expand', 'shrink', 'slow', 'fast', 'multiball', 'life']

INITIAL_LIVES = 3
POINTS_PER_BRICK = 100

FONT_SIZES = {
    'large': 72,
    'medium': 48,
    'small': 36
}

CHINESE_FONTS = [
    'simhei',
    'simsun',
    'msyh',
    'kaiti',
    'nsimsun'
]

def get_chinese_font():
    pygame.init()
    available_fonts = pygame.font.get_fonts()
    for font_name in CHINESE_FONTS:
        if font_name in available_fonts:
            return font_name
    return None
