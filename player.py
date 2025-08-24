import circleshape
import pygame
import constants
from shot import bullet

class Player(circleshape.CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
    
    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        #print([a, b, c])
        return [a, b, c]
    
    def draw(self, screen):
        unit_points = self.triangle()
        pygame.draw.polygon(screen, "white", unit_points, 2)
    
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * constants.PLAYER_SPEED * dt

    def shoot(self, dt):
        one_shot = bullet(self.position[0], self.position[1], constants.SHOT_RADIUS)
        #shot_direction = pygame.Vector2(0, 1).rotate(self.rotation)
        one_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation)*constants.PLAYER_SHOOT_SPEED
        

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if self.timer > 0:
            self.timer -= dt
        if keys[pygame.K_a]:
            self.rotate(-1*dt)
            #print(f"Rotate left: {self.rotation}")
        if keys[pygame.K_d]:
            self.rotate(dt)
            #print(f"Rotate right: {self.rotation}")
        if keys[pygame.K_w]:
            self.move(dt)
            #print(f"Moving: {self.position}")
        if keys[pygame.K_s]:
            self.move(-1*dt)
            #print(f"Moving: {self.position}")
        if keys[pygame.K_SPACE]:
            if self.timer <= 0:
                self.shoot(dt)
                self.timer = constants.PLAYER_SHOOT_COOLDOWN
            else:
                pass