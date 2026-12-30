from circleshape import *
from constants import *
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius == ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        rotat = random.uniform(20,50)
        n = self.velocity.rotate(rotat)
        m = self.velocity.rotate(rotat * -1)
        rad = self.radius - ASTEROID_MIN_RADIUS

        i = Asteroid(self.position.x, self.position.y, rad)
        j = Asteroid(self.position.x, self.position.y, rad)
        i.velocity = n * 1.2
        j.velocity = m * 1.2
