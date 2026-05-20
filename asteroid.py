from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        return pygame.draw.circle(
                            screen,
                            "White",
                            (self.position),
                            self.radius,
                            LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        else:
            log_event("asteroid_split")
            
            angle = random.uniform(20, 50)
            
            pos_angle = self.velocity.rotate(angle)
            neg_angle = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            
            new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid.velocity = pos_angle * 1.2
            
            new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid2.velocity = neg_angle * 1.2