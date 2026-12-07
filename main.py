"""
William Rockwell
Frogger Game
12/1/2026
"""

import pygame
import asyncio  
from frogger import *


async def main(): 
    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Frogger")

    clock = pygame.time.Clock()

    frog = create_frog()
    cars = create_cars()

    running = True

    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                move_frog(frog, event.key)

        move_cars(cars)

        if check_collision(frog, cars):
            reset_frog(frog)

        if frog.y <= 50:
            print("You win!")
            reset_frog(frog)

        draw_background(screen)
        draw_cars(screen, cars)
        draw_frog(screen, frog)

        pygame.display.flip()
        clock.tick(60)

        await asyncio.sleep(0)  

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())  