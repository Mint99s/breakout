# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw
import os

def create_assets():
    if not os.path.exists('assets'):
        os.makedirs('assets')
    
    paddle_width = 100
    paddle_height = 20
    paddle = Image.new('RGBA', (paddle_width, paddle_height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(paddle)
    
    draw.rounded_rectangle([0, 0, paddle_width - 1, paddle_height - 1], radius=5, fill=(50, 150, 255), outline=(0, 100, 200), width=2)
    draw.line([10, 10, paddle_width - 10, 10], fill=(100, 200, 255), width=2)
    paddle.save('assets/paddle.png')
    
    ball_radius = 10
    ball_size = ball_radius * 2
    ball = Image.new('RGBA', (ball_size, ball_size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ball)
    
    draw.ellipse([0, 0, ball_size - 1, ball_size - 1], fill=(255, 255, 255), outline=(200, 200, 200), width=1)
    draw.ellipse([2, 2, ball_size - 5, ball_size - 5], fill=(255, 255, 255), outline=(230, 230, 230), width=1)
    draw.ellipse([4, 4, 8, 8], fill=(200, 200, 255), outline=(180, 180, 230), width=1)
    ball.save('assets/ball.png')
    
    brick_width = 70
    brick_height = 30
    
    colors = [
        ('red', (255, 50, 50), (200, 0, 0)),
        ('orange', (255, 165, 0), (200, 130, 0)),
        ('yellow', (255, 255, 50), (200, 200, 0)),
        ('green', (50, 255, 50), (0, 200, 0)),
        ('blue', (50, 150, 255), (0, 100, 200))
    ]
    
    for name, fill_color, outline_color in colors:
        brick = Image.new('RGBA', (brick_width, brick_height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(brick)
        
        draw.rectangle([0, 0, brick_width - 1, brick_height - 1], fill=fill_color, outline=outline_color, width=2)
        draw.line([3, 3, brick_width - 4, 3], fill=(255, 255, 255), width=1)
        draw.line([3, 3, 3, brick_height - 4], fill=(255, 255, 255), width=1)
        brick.save(f'assets/brick_{name}.png')
    
    bg_width = 800
    bg_height = 600
    background = Image.new('RGB', (bg_width, bg_height), (10, 10, 30))
    draw = ImageDraw.Draw(background)
    
    for i in range(0, bg_width, 50):
        draw.line([i, 0, i, bg_height], fill=(20, 20, 40), width=1)
    for j in range(0, bg_height, 50):
        draw.line([0, j, bg_width, j], fill=(20, 20, 40), width=1)
    
    for _ in range(50):
        import random
        x = random.randint(0, bg_width - 1)
        y = random.randint(0, bg_height - 1)
        size = random.randint(1, 3)
        draw.ellipse([x, y, x + size, y + size], fill=(50, 50, 80))
    
    background.save('assets/background.png')
    
    powerup_size = 20
    
    powerups = [
        ('expand', (50, 255, 50), '→'),
        ('shrink', (255, 50, 50), '←'),
        ('slow', (50, 50, 255), 'S'),
        ('fast', (255, 165, 0), 'F'),
        ('multiball', (255, 50, 255), 'M'),
        ('life', (255, 50, 150), '+')
    ]
    
    for name, color, symbol in powerups:
        powerup = Image.new('RGBA', (powerup_size, powerup_size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(powerup)
        
        draw.rectangle([2, 2, powerup_size - 3, powerup_size - 3], fill=color, outline=(255, 255, 255), width=1)
        powerup.save(f'assets/powerup_{name}.png')
    
    print('素材生成完成！')

if __name__ == '__main__':
    create_assets()
