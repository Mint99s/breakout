# -*- coding: utf-8 -*-
import pygame
import sys
from config import *
from paddle import Paddle
from ball import Ball
from brick import Brick
from powerup import PowerUp

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        
        try:
            self.background = pygame.image.load('assets/background.png').convert()
        except FileNotFoundError:
            self.background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            self.background.fill((10, 10, 30))
        
        chinese_font_name = get_chinese_font()
        if chinese_font_name:
            try:
                self.font_large = pygame.font.SysFont(chinese_font_name, 72)
                self.font_medium = pygame.font.SysFont(chinese_font_name, 48)
                self.font_small = pygame.font.SysFont(chinese_font_name, 36)
            except:
                self.font_large = pygame.font.Font(None, 72)
                self.font_medium = pygame.font.Font(None, 48)
                self.font_small = pygame.font.Font(None, 36)
        else:
            self.font_large = pygame.font.Font(None, 72)
            self.font_medium = pygame.font.Font(None, 48)
            self.font_small = pygame.font.Font(None, 36)
        
        self.reset_game()
    
    def reset_game(self):
        self.level = 1
        self.score = 0
        self.lives = INITIAL_LIVES
        self.game_state = 'menu'
        self.paused = False
        
        self.paddle = Paddle()
        self.balls = pygame.sprite.Group()
        self.balls.add(Ball())
        
        self.bricks = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()
        self.active_powerups = {}
        
        self.create_bricks()
        self.paddle.reset()
    
    def create_bricks(self):
        self.bricks.empty()
        
        rows = BRICK_ROWS + (self.level - 1) * 1
        if rows > 8:
            rows = 8
        
        cols = BRICK_COLS
        
        total_bricks_width = cols * (BRICK_WIDTH + BRICK_PADDING) - BRICK_PADDING
        start_x = (SCREEN_WIDTH - total_bricks_width) // 2
        
        for row in range(rows):
            for col in range(cols):
                x = start_x + col * (BRICK_WIDTH + BRICK_PADDING)
                y = BRICK_OFFSET_TOP + row * (BRICK_HEIGHT + BRICK_PADDING)
                brick = Brick(x, y, row, col)
                self.bricks.add(brick)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.game_state == 'playing':
                        self.paused = not self.paused
                    elif self.game_state in ['game_over', 'level_complete']:
                        self.reset_game()
                
                if event.key == pygame.K_SPACE:
                    if self.game_state == 'menu':
                        self.game_state = 'playing'
                        self.reset_ball_position()
                    elif self.game_state == 'ready':
                        self.game_state = 'playing'
                    elif self.game_state == 'game_over' or self.game_state == 'level_complete':
                        if self.game_state == 'game_over':
                            self.reset_game()
                        elif self.game_state == 'level_complete':
                            self.next_level()
    
    def update(self):
        if self.game_state != 'playing' or self.paused:
            return
        
        self.paddle.update()
        self.balls.update()
        self.powerups.update()
        
        for ball in self.balls:
            ball.check_paddle_collision(self.paddle)
        
        for ball in self.balls:
            bricks_hit = pygame.sprite.spritecollide(ball, self.bricks, True)
            for brick in bricks_hit:
                self.score += brick.points
                
                if ball.speed_y < 0:
                    ball.speed_y = abs(ball.speed_y)
                else:
                    ball.speed_y = -abs(ball.speed_y)
                
                if PowerUp.should_drop():
                    powerup = PowerUp(
                        brick.rect.centerx - POWERUP_SIZE // 2,
                        brick.rect.centery - POWERUP_SIZE // 2
                    )
                    self.powerups.add(powerup)
        
        for powerup in self.powerups:
            if pygame.sprite.collide_rect(powerup, self.paddle):
                self.apply_powerup(powerup)
                powerup.kill()
            elif powerup.is_off_screen():
                powerup.kill()
        
        balls_to_remove = []
        for ball in self.balls:
            if ball.is_off_screen():
                balls_to_remove.append(ball)
        
        for ball in balls_to_remove:
            ball.kill()
        
        if len(self.balls) == 0:
            self.lives -= 1
            if self.lives <= 0:
                self.game_state = 'game_over'
            else:
                self.balls.add(Ball())
                self.reset_ball_position()
                self.game_state = 'ready'
        
        if len(self.bricks) == 0 and self.game_state == 'playing':
            self.game_state = 'level_complete'
    
    def apply_powerup(self, powerup):
        powerup_type = powerup.type
        
        if powerup_type == 'expand':
            new_width = min(self.paddle.width + 30, 200)
            self.paddle.set_size(new_width)
        
        elif powerup_type == 'shrink':
            new_width = max(self.paddle.width - 30, 50)
            self.paddle.set_size(new_width)
        
        elif powerup_type == 'slow':
            for ball in self.balls:
                ball.set_speed(0.7)
        
        elif powerup_type == 'fast':
            for ball in self.balls:
                ball.set_speed(1.3)
        
        elif powerup_type == 'multiball':
            new_balls = []
            for ball in self.balls:
                new_ball1 = Ball(-ball.speed_x, ball.speed_y)
                new_ball1.rect.center = ball.rect.center
                new_balls.append(new_ball1)
                
                new_ball2 = Ball(ball.speed_x, -ball.speed_y)
                new_ball2.rect.center = ball.rect.center
                new_balls.append(new_ball2)
            
            for new_ball in new_balls:
                self.balls.add(new_ball)
        
        elif powerup_type == 'life':
            self.lives += 1
    
    def reset_ball_position(self):
        for ball in self.balls:
            ball.reset()
    
    def next_level(self):
        self.level += 1
        self.paddle.reset()
        self.balls.empty()
        self.balls.add(Ball())
        self.powerups.empty()
        self.create_bricks()
        self.reset_ball_position()
        self.game_state = 'ready'
    
    def draw(self):
        self.screen.blit(self.background, (0, 0))
        
        if self.game_state == 'menu':
            self.draw_menu()
        elif self.game_state == 'playing' or self.game_state == 'ready':
            self.draw_game_elements()
            if self.paused:
                self.draw_pause()
            if self.game_state == 'ready':
                self.draw_ready()
        elif self.game_state == 'game_over':
            self.draw_game_elements()
            self.draw_game_over()
        elif self.game_state == 'level_complete':
            self.draw_game_elements()
            self.draw_level_complete()
        
        self.draw_hud()
    
    def draw_game_elements(self):
        self.paddle.update()
        self.screen.blit(self.paddle.image, self.paddle.rect)
        
        for ball in self.balls:
            self.screen.blit(ball.image, ball.rect)
        
        for brick in self.bricks:
            self.screen.blit(brick.image, brick.rect)
        
        for powerup in self.powerups:
            self.screen.blit(powerup.image, powerup.rect)
    
    def draw_hud(self):
        score_text = self.font_small.render(f'分数: {self.score}', True, WHITE)
        lives_text = self.font_small.render(f'生命: {self.lives}', True, WHITE)
        level_text = self.font_small.render(f'关卡: {self.level}', True, WHITE)
        
        self.screen.blit(score_text, (20, 10))
        self.screen.blit(lives_text, (SCREEN_WIDTH - 120, 10))
        self.screen.blit(level_text, (SCREEN_WIDTH // 2 - 40, 10))
    
    def draw_menu(self):
        title = self.font_large.render('打砖块', True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title, title_rect)
        
        instructions = [
            '按空格键开始游戏',
            '使用左右方向键控制挡板',
            '按ESC键暂停游戏'
        ]
        
        for i, text in enumerate(instructions):
            instruction = self.font_medium.render(text, True, WHITE)
            instruction_rect = instruction.get_rect(
                center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + i * 50)
            )
            self.screen.blit(instruction, instruction_rect)
    
    def draw_pause(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.font_large.render('游戏暂停', True, YELLOW)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(pause_text, pause_rect)
        
        resume_text = self.font_medium.render('按ESC键继续', True, WHITE)
        resume_rect = resume_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(resume_text, resume_rect)
    
    def draw_ready(self):
        ready_text = self.font_large.render('准备好了吗?', True, YELLOW)
        ready_rect = ready_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(ready_text, ready_rect)
        
        start_text = self.font_medium.render('按空格键发射', True, WHITE)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
        self.screen.blit(start_text, start_rect)
    
    def draw_game_over(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font_large.render('游戏结束', True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = self.font_medium.render(f'最终分数: {self.score}', True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        level_text = self.font_medium.render(f'达到关卡: {self.level}', True, WHITE)
        level_rect = level_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
        self.screen.blit(level_text, level_rect)
        
        restart_text = self.font_medium.render('按空格键重新开始', True, YELLOW)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4))
        self.screen.blit(restart_text, restart_rect)
    
    def draw_level_complete(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(150)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        level_complete_text = self.font_large.render(f'第 {self.level} 关完成!', True, GREEN)
        level_complete_rect = level_complete_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(level_complete_text, level_complete_rect)
        
        score_text = self.font_medium.render(f'当前分数: {self.score}', True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        next_level_text = self.font_medium.render('按空格键进入下一关', True, YELLOW)
        next_level_rect = next_level_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4))
        self.screen.blit(next_level_text, next_level_rect)
    
    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            
            pygame.display.flip()
            self.clock.tick(FPS)
