import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "purple", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill() #kill this asteroid instance

        if self.radius <= ASTEROID_MIN_RADIUS: #smallest asteroid possible
            return
        
        #spawn additional asteroids based on original asteroid
        log_event("asteroid_split")
        angle = random.uniform(20, 50)

        new_asteroid_1_vector = self.velocity.rotate(angle)
        new_asteroid_2_vector = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid.velocity = new_asteroid_1_vector * 1.2

        asteroid = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid.velocity = new_asteroid_2_vector * 1.2

