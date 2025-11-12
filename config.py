import pygame

# Screen and Grid Configuration
screen_width = 600
screen_height = 600
clock = pygame.time.Clock()

grid_size = 20
grid_width = screen_width / grid_size
grid_height = screen_height / grid_size

# Colors
light_gray = (150, 150, 150)
dark_gray = (200, 200, 200)
food_color = (255, 0, 0)

# Directions
up = (0, -1)
down = (0, 1)
right = (1, 0)
left = (-1, 0)
