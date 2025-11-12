import pygame
from config import screen_width, screen_height, up, down, left, right, grid_size
import random

class Snake:
    def __init__(self):
        self.position = [(screen_width // 2, screen_height // 2)]
        self.lenght = 1
        self.direction = (random.choice([up, down, left, right]))
        self.color = (255, 255, 0)
        self.score = 0
        
    def draw(self, surface):
        for p in self.position:
            rect = pygame.Rect((p[0], p[1]), (grid_size, grid_size))
            pygame.draw.rect(surface, self.color, rect)
            
    def move(self):
        current = self.position[0]
        x, y = self.direction
        new = (current[0] + (x * grid_size), current[1] + (y * grid_size))
        
        if new[0] in range(0, screen_width) and new[1] in range(0, screen_height) and not new in self.position[2:]:
            self.position.insert(0, new)
            if len(self.position) > self.lenght:
                self.position.pop()
        else:
            self.reset()
            
    def reset(self):
        self.lenght = 1
        self.position = [(screen_width // 2, screen_height // 2)]
        self.direction = random.choice([up, down, left, right])
        self.score = 0
        
    def handle_keys(self, keys):
        if keys[pygame.K_UP] or keys[pygame.K_w] and self.direction != down:
            self.direction = up
        elif keys[pygame.K_DOWN] or keys[pygame.K_s] and self.direction != up:
            self.direction = down
        elif keys[pygame.K_LEFT] or keys[pygame.K_a] and self.direction != right:
            self.direction = left
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d] and self.direction != left:
            self.direction = right