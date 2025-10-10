import pygame
import random
from settings import *
import pickle
import os

ACTIONS = ['move_up', 'move_down', 'move_left', 'move_right', 'gather', 'drink', 'eat', 'place_block', 'build_farm', 'harvest_farm']

class QLearner:
    def __init__(self, filename=LEARNING_FILE):
        self.filename = filename
        self.q = self.load_q()

    def load_q(self):
        if os.path.exists(self.filename):
            with open(self.filename, "rb") as f:
                return pickle.load(f)
        return {}

    def save_q(self):
        with open(self.filename, "wb") as f:
            pickle.dump(self.q, f)

    def get(self, state, action):
        return self.q.get((state, action), 0.0)

    def set(self, state, action, value):
        self.q[(state, action)] = value

    def best_action(self, state):
        qs = [self.get(state, a) for a in ACTIONS]
        maxq = max(qs)
        best = [a for a, q in zip(ACTIONS, qs) if q == maxq]
        return random.choice(best)

    def update(self, state, action, reward, next_state, alpha=0.1, gamma=0.9):
        maxq_next = max([self.get(next_state, a) for a in ACTIONS])
        oldq = self.get(state, action)
        self.set(state, action, oldq + alpha * (reward + gamma * maxq_next - oldq))

class Agent:
    COLORS = [(200, 20, 20), (20, 20, 200), (200, 200, 20), (20, 200, 200)]
    brain = QLearner()  # All agents share the same brain for now

    def __init__(self, world, idx):
        self.world = world
        self.idx = idx
        self.spawn()
        self.color = Agent.COLORS[idx % len(Agent.COLORS)]
        self.inventory = {resource: 0 for resource in RESOURCE_TYPES}
        self.food = MAX_FOOD
        self.water = MAX_WATER
        self.energy = MAX_ENERGY
        self.alive = True

    def spawn(self):
        self.x = random.randint(0, WORLD_WIDTH - 1)
        self.y = random.randint(0, WORLD_HEIGHT - 1)

    def state(self):
        # Simple state: food, water, energy, resource at tile, danger
        tile = self.world.tiles[self.x][self.y]
        return (self.food // 20, self.water // 20, self.energy // 20,
                1 if tile.resource else 0, 1 if tile.danger else 0, 1 if tile.block else 0, 1 if tile.farm else 0)

    def pick_action(self, state):
        # Epsilon-greedy
        if random.random() < 0.1:
            return random.choice(ACTIONS)
        else:
            return Agent.brain.best_action(state)

    def step(self):
        if not self.alive:
            return
        state = self.state()
        action = self.pick_action(state)
        reward = self.perform(action)
        next_state = self.state()
        Agent.brain.update(state, action, reward, next_state)
        Agent.brain.save_q()

    def perform(self, action):
        tile = self.world.tiles[self.x][self.y]
        reward = -1  # Penalty each step

        # Movement
        if action == 'move_up' and self.y > 0:
            self.y -= 1
        elif action == 'move_down' and self.y < WORLD_HEIGHT - 1:
            self.y += 1
        elif action == 'move_left' and self.x > 0:
            self.x -= 1
        elif action == 'move_right' and self.x < WORLD_WIDTH - 1:
            self.x += 1

        tile = self.world.tiles[self.x][self.y]

        # Danger
        if tile.danger == 'pit':
            self.alive = False
            reward -= 100
        elif tile.danger == 'predator' and random.random() < 0.3:
            self.alive = False
            reward -= 100

        # Gather
        if action == 'gather' and tile.resource:
            self.inventory[tile.resource] += 1
            if tile.resource == 'food':
                reward += 10
            elif tile.resource == 'water':
                reward += 10
            else:
                reward += 2
            tile.resource = None

        # Drink/eat
        if action == 'drink' and self.inventory['water'] > 0 and self.water < MAX_WATER:
            self.inventory['water'] -= 1
            self.water = min(MAX_WATER, self.water + 20)
            reward += 5
        if action == 'eat' and self.inventory['food'] > 0 and self.food < MAX_FOOD:
            self.inventory['food'] -= 1
            self.food = min(MAX_FOOD, self.food + 20)
            reward += 5

        # Place block
        if action == 'place_block' and self.inventory['wood'] > 0 and not tile.block:
            tile.block = 'wood'
            self.inventory['wood'] -= 1
            reward += 5

        # Build farm
        if action == 'build_farm' and self.inventory['wood'] > 0 and not tile.farm:
            tile.farm = True
            self.inventory['wood'] -= 1
            reward += 7

        # Harvest farm
        if action == 'harvest_farm' and tile.farm and tile.food_growing:
            self.inventory['food'] += 3
            tile.food_growing = False
            reward += 10

        # Needs degrade
        self.food -= 1
        self.water -= 1
        self.energy -= 1

        # Starvation/dehydration
        if self.food <= 0 or self.water <= 0 or self.energy <= 0:
            self.alive = False
            reward -= 100

        return reward

    def update(self):
        if self.alive:
            self.step()

    def draw(self, screen):
        pygame.draw.rect(
            screen,
            self.color,
            (self.x * TILE_SIZE, self.y * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        )