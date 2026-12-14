import pygame
from math import hypot

#init
pygame.init()

screen_width, screen_height = 800, 600
fps = 60
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("p1 engine")
clock = pygame.time.Clock()
font = pygame.font.Font("assets/AdwaitaMono-Regular.ttf", 20)

#constants
Gravity = 0.2
Bounce_retention = 0.75
Impulse_strength = 5
Friction = 0.01
Ball_radius = 25

constant_pointer = 1

constant_dict = {
    1 : "gravity: ",
    2 : "bounciness: ",
    3 : "impulse force: ",
    4 : "friction: ",
    5 : "new ball size: "
}

#colors
white = (255, 255, 255)
bg = (45, 45, 45)

#objects
class Ball:
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.xvel = 0
        self.yvel = 0
        self.radius = radius
        self.gravity = Gravity
        self.bounce_retention = Bounce_retention
        self.impulse_strength = Impulse_strength
        self.grounded = False
    def update(self):
        self.yvel += self.gravity
        self.x += self.xvel
        self.y += self.yvel
    def draw(self, screen):
        pygame.draw.circle(screen, white, (self.x, self.y), self.radius)
    def check_collisions(self):
        #floor collision
        if self.y + self.radius >= screen_height:
            self.y = screen_height - self.radius
            self.yvel = -self.yvel * self.bounce_retention
        #ceiling collision
        if self.y - self.radius <= 0:
            self.y = 0 + self.radius
            self.yvel = -self.yvel * self.bounce_retention
        #wall_r collision
        if self.x + self.radius >= screen_width:
            self.x = screen_width - self.radius
            self.xvel = -self.xvel * self.bounce_retention
        #wall_l collision
        if self.x - self.radius <= 0:
            self.x = 0 + self.radius
            self.xvel = -self.xvel * self.bounce_retention
    def apply_impulse(self, x, y):
        self.xvel += x
        self.yvel += y
    def apply_friction(self, friction):
        if self.y + self.radius >= screen_height:
            self.xvel *= 1 - friction
        if abs(self.xvel) < 0.1:
            self.xvel = 0 

#objects maternity ward
balls = []

running = True
while running:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    dt = clock.tick(fps) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                newborn = Ball(mouse_x, mouse_y, Ball_radius)
                balls.append(newborn)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 2:
            dragging = False

        if event.type == pygame.MOUSEWHEEL:
            if event.y > 0: 
                if selected_constant == Gravity:
                    Gravity += 0.05
                elif selected_constant == Bounce_retention:
                    Bounce_retention += 0.05
                elif selected_constant == Impulse_strength:
                    Impulse_strength += 1
                elif selected_constant == Friction:
                    Friction += 0.01
                elif selected_constant == Ball_radius:
                    Ball_radius += 5
            if event.y < 0:
                if selected_constant == Gravity:
                    Gravity -= 0.05
                elif selected_constant == Bounce_retention:
                    Bounce_retention -= 0.05
                elif selected_constant == Impulse_strength:
                    Impulse_strength -= 1
                elif selected_constant == Friction:
                    Friction -= 0.01
                elif selected_constant == Ball_radius:
                    Ball_radius -= 5


        if event.type == pygame.KEYDOWN:
            for ball in balls:
                if event.key == pygame.K_d: # rightwards x impulse
                    ball.apply_impulse(Impulse_strength, 0)
                if event.key == pygame.K_a: # leftwards x impulse
                    ball.apply_impulse(-Impulse_strength, 0)
                if event.key == pygame.K_s: # downwards y impulse
                    ball.apply_impulse(0, Impulse_strength)
                if event.key == pygame.K_w: # upwards y impulse
                    ball.apply_impulse(0, -Impulse_strength)
            if event.key == pygame.K_1:
                constant_pointer = 1
            if event.key == pygame.K_2:
                constant_pointer = 2
            if event.key == pygame.K_3:
                constant_pointer = 3
            if event.key == pygame.K_4:
                constant_pointer = 4
            if event.key == pygame.K_5:
                constant_pointer = 5
            if event.key == pygame.K_UP:
                if selected_constant == Gravity:
                    Gravity += 0.05
                elif selected_constant == Bounce_retention:
                    Bounce_retention += 0.05
                elif selected_constant == Impulse_strength:
                    Impulse_strength += 1
                elif selected_constant == Friction:
                    Friction += 0.01
                elif selected_constant == Ball_radius:
                    Ball_radius += 5
            if event.key == pygame.K_DOWN:
                if selected_constant == Gravity:
                    Gravity -= 0.05
                elif selected_constant == Bounce_retention:
                    Bounce_retention -= 0.05
                elif selected_constant == Impulse_strength:
                    Impulse_strength -= 1
                elif selected_constant == Friction:
                    Friction -= 0.01
                elif selected_constant == Ball_radius:
                    Ball_radius -= 5
            if event.key == pygame.K_0:
                balls.clear()

    match constant_pointer:
        case 1:
            selected_constant = Gravity
        case 2:
            selected_constant = Bounce_retention
        case 3:
            selected_constant = Impulse_strength
        case 4:
            selected_constant = Friction
        case 5:
            selected_constant = Ball_radius

    #text actions
    constant_bar = font.render(f"{constant_dict[constant_pointer]}{round(selected_constant, 2)}", True, white)

    screen.fill(bg)

    #ball actions
    for ball in balls:
        ball.update()
        ball.check_collisions()
        ball.apply_friction(Friction)
        ball.draw(screen)

    screen.blit(constant_bar, (10, 10))
    pygame.display.flip()

pygame.quit()
exit()
