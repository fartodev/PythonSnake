import pygame
import random
from config import grid_size, grid_width, grid_height

class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = (0, 0, 255)
        self.random_pos()
        
    def random_pos(self):
        self.position = (random.randint(0, grid_width - 1) * grid_size, random.randint(0, grid_height - 1) * grid_size)
        
    def draw(self, surface):
        rect = pygame.Rect((self.position[0], self.position[1]), (grid_size, grid_size))
        pygame.draw.rect(surface, self.color, rect)