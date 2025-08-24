import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import bullet
from player import Player
from constants import *

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    
    # Initialize the game clock and screen    
    fps_clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Establish groups for drawing/updating particular objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroid_group = pygame.sprite.Group()
    bullet_group = pygame.sprite.Group()

    # Adding objects to the relevant group
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroid_group)
    AsteroidField.containers = (updatable)
    bullet.containers = (updatable, drawable, bullet_group)

    unit = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    field = AsteroidField()
    
    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt)
        screen.fill("black")
        for item in asteroid_group:
            if item.collision_detection(unit) == True:
                print("Game over!")
                pygame.quit()
                sys.exit()
            for bullet_shot in bullet_group:
                if item.collision_detection(bullet_shot) == True:
                    item.split()
                    bullet_shot.kill()
                    bullet_shot.remove()
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = fps_clock.tick(60)/1000

if __name__ == "__main__":
    main()
