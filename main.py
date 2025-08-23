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
    unit = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    
    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        unit.update(dt)
        screen.fill("black")
        unit.draw(screen)
        pygame.display.flip()
        dt = fps_clock.tick(60)/1000

if __name__ == "__main__":
    main()
