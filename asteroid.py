from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame
import random
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            old_radius = self.radius
            random_angle = random.uniform(20, 50)
            first_vector = self.velocity.rotate(random_angle)
            second_vector = self.velocity.rotate(random_angle * -1)
            new_radius = old_radius - ASTEROID_MIN_RADIUS

            new_first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            new_first_asteroid.velocity = first_vector * 1.2

            new_second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            new_second_asteroid.velocity = second_vector * 1.2
