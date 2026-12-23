from pathlib import Path

BASE_DIR = Path(__file__).parent
LEVELS_DIR = BASE_DIR / "levels"
ASSETS_DIR = BASE_DIR / "assets"
SPRITES_DIR = ASSETS_DIR / "sprites"

SCREEN_W = 1024
SCREEN_H = 640
TITLE = "Свет и Тень"

TILE_SCALING = 1.0
PLAYER_SPEED = 180