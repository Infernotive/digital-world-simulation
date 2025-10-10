import pygame
import random
from settings import *

class Tile:
    def __init__(self, x, y, resource=None, danger=None, block=None, farm=False):
        self.x = x
        self.y = y
        self.resource = resource
        self.danger = danger
        self.block = block
        self.farm = farm
        self.food_growing = False

    def draw(self, screen):
        color = (50, 200, 50) if self.resource == 'food' else \
                (20, 100, 200) if self.resource == 'water' else \
                (120, 70, 40) if self.block == 'wood' else \
                (110, 110, 120)
        if self.danger == 'pit':
            color = (40, 20, 20)
        elif self.danger == 'predator':
            color = (200, 40, 40)
        elif self.farm:
            color = (100, 200, 100) if self.food_growing else (130, 90, 60)
        pygame.draw.rect(
            screen,
            color,
            (self.x * TILE_SIZE, self.y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        )

class World:
    def __init__(self):
        self.tiles = [
            [Tile(x, y,
                  resource=random.choice(RESOURCE_TYPES) if random.random() < 0.1 else None,
                  danger=random.choice(DANGER_TYPES) if random.random() < 0.02 else None)
             for y in range(WORLD_HEIGHT)]
            for x in range(WORLD_WIDTH)
        ]

    def update(self):
        # Grow food on farm plots
        for x in range(WORLD_WIDTH):
            for y in range(WORLD_HEIGHT):
                tile = self.tiles[x][y]
                if tile.farm and not tile.food_growing and random.random() < 0.01:
                    tile.food_growing = True

    def draw(self, screen):
        for x in range(WORLD_WIDTH):
            for y in range(WORLD_HEIGHT):
                self.tiles[x][y].draw(screen)