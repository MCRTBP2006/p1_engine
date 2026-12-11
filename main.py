import pygame

#init
pygame.init()

screen_width, screen_height = 800, 600
fps = 60
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("p1 engine")
clock = pygame.time.Clock()

#constants
gravity = 0.1

#object attributes
ball_pos = pygame.Vector2(400, 300) # replace with mouse cursor pos later
ball_yvel = 0

#colors
white = (255, 255, 255)
bg = (45, 45, 45)

running = True
while running:
    dt = clock.tick(fps) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ball_yvel += gravity
    ball_pos.y += ball_yvel

    if ball_pos.y + 25 >= screen_height:
        ball_yvel = 0
        ball_pos.y = screen_height - 25

    screen.fill(bg)
    pygame.draw.circle(screen, white, ball_pos, 25)
    pygame.display.flip()

pygame.quit()
exit()