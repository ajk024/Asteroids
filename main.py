import pygame
from constants import *
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt: float = 0.0

    updatable = pygame.sprite.Group() #updatable objects
    drawable = pygame.sprite.Group()  #drawable objects
    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)


    while True:
        log_state()
        for event in pygame.event.get(): #event queue loop
            if event.type == pygame.QUIT:
                return

        
        screen.fill("blue")

        updatable.update(dt)
        for item in drawable:
            item.draw(screen)

        #use groups instead of the below
        #player.update(dt)
        #player.draw(screen) #after screen.fill and before .flip

        
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000

        
        

if __name__ == "__main__":
    main()
