import pygame
from settings import *
from world import World
from agent import Agent

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Digital World Simulation")
    clock = pygame.time.Clock()
    world = World()
    agents = [Agent(world, i) for i in range(NUM_AGENTS)]

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        world.update()
        for agent in agents:
            agent.update()

        screen.fill(BACKGROUND_COLOR)
        world.draw(screen)
        for agent in agents:
            agent.draw(screen)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()