import circleshape
import pygame
import constants

class bullet(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, radius=constants.SHOT_RADIUS, width=2)
    
    def update(self, dt):
        self.position += self.velocity * dt