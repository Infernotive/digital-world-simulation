import pygame
import random
from settings import *

class Tile:
    def __init__(self, x, y, resource=None):
        self.x = x
        self.y = y
        self.resource = resource

    def draw(self, screen):
        color = (50, 200, 50) if self.resource else (100, 100, 120)
        pygame.draw.rect(
            screen,
            color,
            (self.x * TILE_SIZE, self.y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        )

class World:
    def __init__(self):
        self.tiles = [
            [Tile(x, y, resource=random.choice(RESOURCE_TYPES) if random.random() < 0.1 else None)
             for y in range(WORLD_HEIGHT)]
            for x in range(WORLD_WIDTH)
        ]

    def update(self):
        # For now, world does not update on its own
        pass

    def draw(self, screen):
        for x in range(WORLD_WIDTH):
            for y in range(WORLD_HEIGHT):
                self.tiles[x][y].draw(screen)