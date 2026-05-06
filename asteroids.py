import random

import pygame
from logger import log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

class Asteroids(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(
            surface,
            (255, 255, 255),
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        first_velocity = self.velocity.rotate(angle)
        second_velocity = self.velocity.rotate(-angle)
        new_radius = max(self.radius - ASTEROID_MIN_RADIUS, ASTEROID_MIN_RADIUS)
        new_speed = self.velocity.length() * 1.2
        first_velocity.scale_to_length(new_speed)
        second_velocity.scale_to_length(new_speed)

        first_child = Asteroids(self.position.x, self.position.y, new_radius)
        first_child.velocity = first_velocity
        second_child = Asteroids(self.position.x, self.position.y, new_radius)
        second_child.velocity = second_velocity
