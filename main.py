import pygame
from settings import *
from world import World
from agent import Agent

def create_agents(world):
    return [Agent(world, i) for i in range(NUM_AGENTS)]

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Digital World Simulation")
    clock = pygame.time.Clock()

    while True:
        world = World()
        agents = create_agents(world)
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

            world.update()
            all_dead = True
            for agent in agents:
                agent.update()
                if agent.alive:
                    all_dead = False

            screen.fill(BACKGROUND_COLOR)
            world.draw(screen)
            for agent in agents:
                if agent.alive:
                    agent.draw(screen)
            pygame.display.flip()
            clock.tick(FPS)

            if all_dead:
                break  # Restart world and agents, keep learning

if __name__ == "__main__":
    main()