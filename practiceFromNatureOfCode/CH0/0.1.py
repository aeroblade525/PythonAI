import pygame
import random

WIDTH, HEIGHT = 640, 360
FPS = 60
SPEED = 240  # pixels per second

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nature of Code - 0.1")
clock = pygame.time.Clock()

player = pygame.FRect(0, 0, 10, 10)
player.center = (WIDTH / 2, HEIGHT / 2)

TRAIL_LENGTH = 120
trail = []


def randomMovement(dt):
    step = SPEED * dt
    choice = random.randint(0, 3)
    if choice == 0:
        player.centerx += step
    elif choice == 1:
        player.centerx -= step
    elif choice == 2:
        player.centery += step
    elif choice == 3:
        player.centery -= step
    # elif choice == 4:
    #     player.centerx += step
    # elif choice == 5:
    #     player.centery += step


running = True
while running:
    dt = clock.tick(FPS) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    randomMovement(dt)

    player.clamp_ip(screen.get_rect())

    trail.append(player.copy())
    if len(trail) > TRAIL_LENGTH:
        trail.pop(0)

    screen.fill((255, 255, 255))
    for ghost in trail:
        pygame.draw.rect(screen, (50, 120, 220), ghost)
    pygame.draw.rect(screen, (50, 120, 220), player)
    pygame.display.flip()

pygame.quit()
