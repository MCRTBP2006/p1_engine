import pygame

pygame.init()

screen_width, screen_height = 800, 600
fps = 60
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("p1 engine")
clock = pygame.time.Clock()

running = True
while running:
    dt = clock.tick(fps) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill((45, 45, 45))
    pygame.display.flip()

pygame.quit()
exit()