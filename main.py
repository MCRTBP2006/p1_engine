import pygame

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
Ball_radius = 25
Friction = 0.01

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
ball = Ball(screen_width/2, screen_height/2, Ball_radius)
balls = []

running = True
while running:
    dt = clock.tick(fps) / 1000.0
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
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
            if event.key == pygame.K_SPACE:
                newborn = Ball(screen_width/2, screen_height/2, Ball_radius)
                balls.append(newborn)


    #text actions
    status_bar = font.render(f"{round(ball.xvel, 2)}, {round(ball.yvel, 2)}", True, white)

    screen.fill(bg)

    #ball actions
    for ball in balls:
        ball.update()
        ball.check_collisions()
        ball.apply_friction(Friction)
        ball.draw(screen)

    screen.blit(status_bar, (10, 10))
    pygame.display.flip()

pygame.quit()
exit()