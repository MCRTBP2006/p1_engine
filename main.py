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
bounce_retention = 0.75
floor = screen_height
ceiling = 0
wall_right = screen_width
wall_left = 0

#object attributes
ball_y = screen_height / 2 # replace both with mouse pos later
ball_x = screen_width / 2
ball_yvel = 0
ball_radius = 25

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
    ball_y += ball_yvel

    if ball_y + ball_radius >= floor:
        ball_y = screen_height - ball_radius
        ball_yvel = -ball_yvel * bounce_retention

    screen.fill(bg)
    pygame.draw.circle(screen, white, (ball_x, ball_y), ball_radius)
    pygame.display.flip()

pygame.quit()
exit()