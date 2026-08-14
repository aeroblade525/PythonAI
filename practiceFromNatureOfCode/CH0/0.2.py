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
    mouse_x, mouse_y = pygame.mouse.get_pos()

    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    weights = []
    for dx, dy in directions:
        toward = (dx > 0 and mouse_x > player.centerx) or (
            dx < 0 and mouse_x < player.centerx
        ) or (dy > 0 and mouse_y > player.centery) or (
            dy < 0 and mouse_y < player.centery
        )
        weights.append(1.5 if toward else 1.0)

    dx, dy = random.choices(directions, weights)[0]
    player.centerx += dx * step
    player.centery += dy * step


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
