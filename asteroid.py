from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS, ASTEROID_SPAWN_RATE_SECONDS, ASTEROID_KINDS
from logger import log_event
from random import uniform
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = uniform(20, 50)
            positive_vel = self.velocity
            negative_vel = -self.velocity
            self.radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid_1 = Asteroid(self.position.x, self.position.y, self.radius)
            new_asteroid_2 = Asteroid(self.position.x, self.position.y, self.radius)
            new_asteroid_1.velocity = positive_vel * 1.2
            new_asteroid_2.velocity = negative_vel * 1.2
    
    
