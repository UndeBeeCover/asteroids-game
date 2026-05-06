import pygame
import sys

from shot import Shot
from logger import log_event, log_state
from player import Player
from asteroids import Asteroids
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from asteroidfield import AsteroidField

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
    dt = 0
    running = True

    # Create player at the middle of the screen
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Asteroids.containers = asteroids, updatable, drawable
    AsteroidField.containers = updatable
    asteroidfield = AsteroidField()
    Shot.containers = shots, updatable, drawable

    updatable.add(player)
    drawable.add(player)



    log_state()
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        log_state()
        screen.fill((0, 0, 0))

        # Update and draw sprites
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()
        clock.tick(60)
        dt = clock.get_time() / 1000.0

        for asteroid in list(asteroids):
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in list(shots):
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    break


    pygame.quit()

if __name__ == "__main__":
    main()
