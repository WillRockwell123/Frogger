
"""
Will Rockwell
Functions-Frogger
12/1/2026
"""

import pygame


def create_frog():
    """Creates the player's frog."""
    return pygame.Rect(380, 550, 40, 40)


def create_cars():
    """Creates the cars on the road; made some bigger than others to seem like semis/trucks"""
    cars = [
        pygame.Rect(0, 100, 80, 40),
        pygame.Rect(300, 200, 80, 40),
        pygame.Rect(500, 300, 80, 40),
        pygame.Rect(100, 400, 80, 40)
    ]

    return cars


def draw_background(screen):
    """Draws the road and safe zones."""
    screen.fill((50, 50, 50))

    # Top grass/finish area
    pygame.draw.rect(screen, (0, 120, 0),
                     (0, 0, 800, 80))

    # Bottom grass/start area
    pygame.draw.rect(screen, (0, 120, 0),
                     (0, 500, 800, 100))

    # Road markings/white stripes dowm the middle: used rectangles anyways.
    for y in range(170, 500, 100):
        for x in range(0, 800, 80):
            pygame.draw.rect(screen, (255, 255, 255),
                             (x, y, 40, 5))


def draw_frog(screen, frog):
    """Draws users frog."""
    pygame.draw.rect(screen, (0, 255, 0), frog)


def draw_cars(screen, cars):
    """Draws the cars on the road."""
    for car in cars:
        pygame.draw.rect(screen, (255, 0, 0), car)


def move_frog(frog, key):
    """Moves the frog using arrow keys"""
    if key == pygame.K_UP:
        frog.y -= 50

    elif key == pygame.K_DOWN:
        frog.y += 50

    elif key == pygame.K_LEFT:
        frog.x -= 50

    elif key == pygame.K_RIGHT:
        frog.x += 50

    frog.clamp_ip(pygame.Rect(0, 0, 800, 600))


def move_cars(cars):
    """Moves the cars across the screen."""
    for car in cars:
        car.x += 3

        if car.x > 800:
            car.x = -80


def check_collision(frog, cars):
    """Checks whether a car and frog collide."""
    for car in cars:
        if frog.colliderect(car):
            return True

    return False


def reset_frog(frog):
    """Resets frog to start"""
    frog.x = 380
    frog.y = 550

