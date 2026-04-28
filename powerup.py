# -*- coding: utf-8 -*-
import pygame
import random
from config import SCREEN_HEIGHT, POWERUP_SIZE, POWERUP_SPEED, POWERUP_TYPES

class PowerUp(pygame.sprite.Sprite):
    TYPE_COLORS = {
        'expand': (50, 255, 50),
        'shrink': (255, 50, 50),
        'slow': (50, 50, 255),
        'fast': (255, 165, 0),
        'multiball': (255, 50, 255),
        'life': (255, 50, 150)
    }
    
    TYPE_NAMES = {
        'expand': '挡板扩大',
        'shrink': '挡板缩小',
        'slow': '小球减速',
        'fast': '小球加速',
        'multiball': '多球模式',
        'life': '增加生命'
    }
    
    def __init__(self, x, y, powerup_type=None):
        super().__init__()
        
        if powerup_type is None:
            powerup_type = random.choice(POWERUP_TYPES)
        
        self.type = powerup_type
        self.name = self.TYPE_NAMES.get(self.type, self.type)
        
        try:
            self.image = pygame.image.load(f'assets/powerup_{self.type}.png').convert_alpha()
            self.image = pygame.transform.scale(self.image, (POWERUP_SIZE, POWERUP_SIZE))
        except FileNotFoundError:
            self.image = pygame.Surface((POWERUP_SIZE, POWERUP_SIZE), pygame.SRCALPHA)
            color = self.TYPE_COLORS.get(self.type, (255, 255, 255))
            pygame.draw.rect(self.image, color, (2, 2, POWERUP_SIZE - 4, POWERUP_SIZE - 4))
            pygame.draw.rect(self.image, (255, 255, 255), (2, 2, POWERUP_SIZE - 4, POWERUP_SIZE - 4), 1)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = POWERUP_SPEED
    
    def update(self):
        self.rect.y += self.speed
    
    def is_off_screen(self):
        return self.rect.top > SCREEN_HEIGHT
    
    @staticmethod
    def should_drop():
        return random.random() < 0.2
