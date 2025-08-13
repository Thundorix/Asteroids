import pygame

from player import Player
from constants import *

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_HEIGHT, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT/ 2)
    dt = 0
    
    while True:
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return


        screen.fill("black")
        player.update(dt)
        player.draw(screen)
        pygame.display.flip()
        
        # Limiting the framerate to 60 FPS
        dt = clock.tick(60) / 1000.0


if __name__ == "__main__":
    main()
