import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import CAPTION, SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from shot import Shot

# Main function
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Initialization and screen size setting
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # Set a caption
    pygame.display.set_caption(CAPTION)
    
    # Create a clock object for frame rate control
    clock = pygame.time.Clock()
    
    # Create a container for managing sprite objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    
    asteroid_field = AsteroidField()

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        
        # Loop throuhg asteroids to see if one hits the player
        for asteroid in asteroids:
            if asteroid.collides_with(player):
               log_event("player_hit")
               print("Game over!")
               sys.exit()
               
            for shot in shots:
                if asteroid.collides_with(shot):
                   log_event("asteroid_shot")
                   shot.kill()
                   asteroid.split()

        
        screen.fill("black")
        
        # Draw objects that are in drawable containers
        for obj in drawable:
            obj.draw(screen)

        # Update display
        pygame.display.flip()


        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000

# If the modules name is main call the main function
if __name__ == "__main__":
    main()
