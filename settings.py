# Settings for the simulation

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 30

BACKGROUND_COLOR = (30, 30, 40)

TILE_SIZE = 20
WORLD_WIDTH = 40  # in tiles
WORLD_HEIGHT = 30  # in tiles

NUM_AGENTS = 2
RESOURCE_TYPES = ['wood', 'stone', 'food', 'water']
DANGER_TYPES = ['pit', 'predator']
BUILDABLE_BLOCKS = ['wood', 'stone', 'farm']

# Agent needs
MAX_FOOD = 100
MAX_WATER = 100
MAX_ENERGY = 100

LEARNING_FILE = "agent_brain.pkl"