# -*- coding: utf-8 -*-
import pygame
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BALL_RADIUS, BALL_SPEED_X, BALL_SPEED_Y

class Ball(pygame.sprite.Sprite):
    def __init__(self, speed_x=None, speed_y=None):
        super().__init__()
        self.radius = BALL_RADIUS
        self.diameter = self.radius * 2
        
        try:
            self.image = pygame.image.load('assets/ball.png').convert_alpha()
            self.image = pygame.transform.scale(self.image, (self.diameter, self.diameter))
        except FileNotFoundError:
            self.image = pygame.Surface((self.diameter, self.diameter), pygame.SRCALPHA)
            pygame.draw.circle(self.image, (255, 255, 255), (self.radius, self.radius), self.radius)
            pygame.draw.circle(self.image, (200, 200, 200), (self.radius, self.radius), self.radius, 1)
        
        self.rect = self.image.get_rect()
        self.base_speed_x = BALL_SPEED_X
        self.base_speed_y = BALL_SPEED_Y
        self.speed_x = speed_x if speed_x is not None else (self.base_speed_x if random.choice([True, False]) else -self.base_speed_x)
        self.speed_y = speed_y if speed_y is not None else self.base_speed_y
        
        self.reset()
    
    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y
        
        if self.rect.left <= 0:
            self.rect.left = 0
            self.speed_x = abs(self.speed_x)
        if self.rect.right >= SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.speed_x = -abs(self.speed_x)
        if self.rect.top <= 0:
            self.rect.top = 0
            self.speed_y = abs(self.speed_y)
    
    def check_paddle_collision(self, paddle):
        if self.rect.colliderect(paddle.rect):
            if self.speed_y > 0:
                self.speed_y = -abs(self.speed_y)
                
                paddle_center = paddle.rect.centerx
                ball_center = self.rect.centerx
                offset = (ball_center - paddle_center) / (paddle.width / 2)
                max_angle_speed = 6
                
                self.speed_x = offset * max_angle_speed
                
                min_speed = 2
                if abs(self.speed_x) < min_speed:
                    self.speed_x = min_speed if self.speed_x >= 0 else -min_speed
                
                self.rect.bottom = paddle.rect.top
    
    def is_off_screen(self):
        return self.rect.top > SCREEN_HEIGHT
    
    def reset(self):
        self.rect.centerx = SCREEN_WIDTH // 2
        self.rect.bottom = SCREEN_HEIGHT - 60
        self.speed_x = self.base_speed_x if random.choice([True, False]) else -self.base_speed_x
        self.speed_y = self.base_speed_y
    
    def set_speed(self, multiplier):
        if self.speed_x != 0:
            self.speed_x = (self.speed_x / abs(self.speed_x)) * abs(self.base_speed_x * multiplier)
        if self.speed_y != 0:
            self.speed_y = (self.speed_y / abs(self.speed_y)) * abs(self.base_speed_y * multiplier)
