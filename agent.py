import pygame
import random
from settings import *

class Agent:
    COLORS = [(200, 20, 20), (20, 20, 200), (200, 200, 20), (20, 200, 200)]

    def __init__(self, world, idx):
        self.world = world
        self.idx = idx
        self.x = random.randint(0, WORLD_WIDTH-1)
        self.y = random.randint(0, WORLD_HEIGHT-1)
        self.color = Agent.COLORS[idx % len(Agent.COLORS)]
        self.inventory = {resource: 0 for resource in RESOURCE_TYPES}
        self.energy = 100

    def update(self):
        # Random movement for now, replace with smarter logic later!
        dx, dy = random.choice([(1,0), (-1,0), (0,1), (0,-1), (0,0)])
        self.x = max(0, min(WORLD_WIDTH-1, self.x + dx))
        self.y = max(0, min(WORLD_HEIGHT-1, self.y + dy))

        # Try to gather resource if on a resource tile
        tile = self.world.tiles[self.x][self.y]
        if tile.resource:
            self.inventory[tile.resource] += 1
            tile.resource = None  # Resource consumed

        self.energy -= 1
        if self.energy <= 0:
            self.energy = 100  # Respawn for now

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            (self.x * TILE_SIZE, self.y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        )