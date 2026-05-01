import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

# Class representing an asteroid object
class Asteroid(CircleShape):
    
    # Constructor
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        
    # Large asteroids split into two medium asteroids
    # Medium asteroids split into two small asteroids
    # Small asteroids disappear when destroyed
    # After splitting, the new smaller asteroids move faster.
    # After splitting, the new smaller asteroids move in new random directions
    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")

            # random angle in degrees between 20 and 50
            angle = random.uniform(20, 50)

             # rotate velocity to get two new directions (pygame Vector2.rotate expects degrees)
            v1 = self.velocity.rotate(angle)
            v2 = self.velocity.rotate(-angle)

            # compute new radius for fragments
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            # create two smaller asteroids at the same position
            a1 = Asteroid(self.position.x, self.position.y, new_radius)
            a2 = Asteroid(self.position.x, self.position.y, new_radius)

            # give them velocities, slightly faster
            a1.velocity = v1 * 1.2
            a2.velocity = v2 * 1.2