# assets_loader.py

from email.mime import image
from importlib.resources import path
from math import floor

import pygame

CELL_SIZE = 60

def load_image(path):

    image = pygame.image.load(path).convert_alpha()

    image = pygame.transform.scale(
        image,
        (CELL_SIZE, CELL_SIZE)
    )

    return image

def load_assets():

    assets = {}

# =====================
# IMAGES
# =====================

    assets["robot"] = load_image(
        "assets/icons8-wall-e-48.png"
    )

    assets["wall"] = load_image(
        "assets/wall.png"
    )

    assets["red_box"] = load_image(
        "assets/red_box.png"
    )

    assets["blue_box"] = load_image(
        "assets/blue_box.png"
    )

    assets["yellow_box"] = load_image(
        "assets/yellow_box.png"
    )

    assets["green_box"] = load_image(
        "assets/green_box.png"
    )

# =====================
# FLOOR
# =====================

    floor = pygame.Surface(
        (CELL_SIZE, CELL_SIZE)
    )

    floor.fill(
        (35, 43, 58)
    )

    assets["floor"] = floor

# =====================
# GOAL
# =====================

    goal = pygame.Surface(
        (CELL_SIZE, CELL_SIZE)
    )

    goal.fill(
        (90, 110, 160)
    )

    assets["goal"] = goal

# =====================
# CHECKED BOX
# =====================

    checked = pygame.Surface(
        (CELL_SIZE, CELL_SIZE)
    )

    checked.fill(
        (100, 180, 120)
    )

    assets["checked"] = checked

    assets["pickup_sound"] = pygame.mixer.Sound(
        "assets/pickup.wav"
    )

    return assets
