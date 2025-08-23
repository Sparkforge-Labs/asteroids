import pygame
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

    unit = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    
    # Adding objects to the relevant group
    updatable.add(unit)
    drawable.add(unit)
    
    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt)
        screen.fill("black")
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()
        dt = fps_clock.tick(60)/1000

if __name__ == "__main__":
    main()
