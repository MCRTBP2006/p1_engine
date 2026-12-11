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
impulse_strength = 5

#object attributes
ball_y = screen_height / 2 # replace both with mouse pos later
ball_x = screen_width / 2
ball_yvel = 0
ball_xvel = 0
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
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d: # rightwards x impulse
                ball_xvel += impulse_strength
            if event.key == pygame.K_a: # leftwards x impulse
                ball_xvel -= impulse_strength
            if event.key == pygame.K_s: # downwards y impulse
                ball_yvel += impulse_strength
            if event.key == pygame.K_w: # upwards x impulse
                ball_yvel -= impulse_strength

    ball_yvel += gravity
    ball_y += ball_yvel
    ball_x += ball_xvel

    #floor collision
    if ball_y + ball_radius >= screen_height:
        ball_y = screen_height - ball_radius
        ball_yvel = -ball_yvel * bounce_retention
    #ceiling collision
    if ball_y - ball_radius <= 0:
        ball_y = 0 + ball_radius
        ball_yvel = -ball_yvel * bounce_retention
    #wall_r collision
    if ball_x + ball_radius >= screen_width:
        ball_x = screen_width - ball_radius
        ball_xvel = -ball_xvel * bounce_retention
    #wall_l collision
    if ball_x - ball_radius <= 0:
        ball_x = 0 + ball_radius
        ball_xvel = -ball_xvel * bounce_retention

    screen.fill(bg)
    pygame.draw.circle(screen, white, (ball_x, ball_y), ball_radius)
    pygame.display.flip()

pygame.quit()
exit()