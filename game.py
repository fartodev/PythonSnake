import pygame, sys, random
from food import Food
from config import screen_width, screen_height, grid_size, grid_width, grid_height, light_gray, dark_gray, up, down, right, left, clock
from snake import Snake

def draw_grid(surface):
    for y in range(0, int(grid_height)):
        for x in range(0, int(grid_width)):
            if (x + y) % 2 == 0:
                light = pygame.Rect((x * grid_size, y * grid_size), (grid_size, grid_size))
                pygame.draw.rect(surface, light_gray, light)
            else:
                dark = pygame.Rect((x * grid_size, y * grid_size), (grid_size, grid_size))
                pygame.draw.rect(surface, dark_gray, dark)

def main():
    pygame.init()
    screen = pygame.display.set_mode((screen_width, screen_height))
    font= pygame.font.SysFont("Verdana", 20)
    surface = pygame.Surface((screen.get_size()))
    surface = surface.convert()
    
    food = Food()
    snake = Snake()

    while True:
        clock.tick(5)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        keys = pygame.key.get_pressed()
        snake.handle_keys(keys)
        snake.move()
        
        draw_grid(surface)
        if snake.position[0] == food.position:
            snake.lenght += 1
            snake.score += 1
            food.random_pos()
            
        food.draw(surface)
        snake.draw(surface)
        screen.blit(surface, (0, 0))
        score_text = font.render(f"Score: {0}",format(snake.score), (255, 255, 255))
        screen.blit(score_text, (10, 10))

        pygame.display.update()
    
main()