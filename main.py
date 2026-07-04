import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt: float = 0.0

    updatable = pygame.sprite.Group() #updatable objects
    drawable = pygame.sprite.Group()  #drawable objects
    asteroids = pygame.sprite.Group() #asteroid objects
    shots = pygame.sprite.Group() #bullet objects

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)


    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get(): #event queue loop
            if event.type == pygame.QUIT:
                return

        
        screen.fill("blue")

        updatable.update(dt)

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill() #.kill() is a built-in feature of Pygame sprites
                    #asteroid.kill()
                    asteroid.split()

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()



        for item in drawable:
            item.draw(screen)

        #use groups instead of the below
        #player.update(dt)
        #player.draw(screen) #after screen.fill and before .flip

        
        
        pygame.display.flip()
        dt = clock.tick(60) / 1000

        
        

if __name__ == "__main__":
    main()
