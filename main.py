# -*- coding: utf-8 -*-
import pygame
import sys
import os

os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'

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
