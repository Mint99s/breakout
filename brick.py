# -*- coding: utf-8 -*-
import pygame
from config import BRICK_WIDTH, BRICK_HEIGHT, POINTS_PER_BRICK

class Brick(pygame.sprite.Sprite):
    COLORS = ['red', 'orange', 'yellow', 'green', 'blue']
    
    def __init__(self, x, y, row, col, color_index=None):
        super().__init__()
        self.row = row
        self.col = col
        
        if color_index is None:
            color_index = row % len(self.COLORS)
        
        self.color = self.COLORS[color_index]
        self.points = POINTS_PER_BRICK * (color_index + 1)
        
        try:
            self.image = pygame.image.load(f'assets/brick_{self.color}.png').convert_alpha()
        except FileNotFoundError:
            colors = {
                'red': (255, 50, 50),
                'orange': (255, 165, 0),
                'yellow': (255, 255, 50),
                'green': (50, 255, 50),
                'blue': (50, 150, 255)
            }
            self.image = pygame.Surface((BRICK_WIDTH, BRICK_HEIGHT))
            self.image.fill(colors.get(self.color, (100, 100, 100)))
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.width = BRICK_WIDTH
        self.height = BRICK_HEIGHT
