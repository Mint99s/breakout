# -*- coding: utf-8 -*-
import sys
import os

if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'

import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT
from game import Game

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('打砖块 - Breakout Game')
    
    game = Game(screen)
    
    try:
        game.run()
    except Exception as e:
        print(f'游戏出错: {e}')
        pygame.quit()
        sys.exit(1)

if __name__ == '__main__':
    main()
