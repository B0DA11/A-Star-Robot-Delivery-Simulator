# main.py

import pygame
import copy

from grid_data import grid, points, DELETE_OBSTACLE
from astar import calculate_full_route
from robot import Robot
from renderer import Renderer
from assets_loader import load_assets

# ==========================

# SETTINGS

# ==========================

WIDTH = 1085
HEIGHT = 750

FPS = 10

# ==========================

# INIT

# ==========================

pygame.init()

screen = pygame.display.set_mode(
(WIDTH, HEIGHT)
)

pygame.display.set_caption(
"A* Pathfinding Robot Delivery Simulator"
)

clock = pygame.time.Clock()

renderer = Renderer()

assets = load_assets()

# ==========================

# BEFORE DELETE

# ==========================

before_grid = copy.deepcopy(grid)

before_path, before_cost, before_nodes, before_segments = (
calculate_full_route(
before_grid,
points
)
)

robot = Robot(
points[0][1]
)

current_path = before_path

current_cost = before_cost

current_nodes = before_nodes

current_segments = before_segments

after_cost = None

deleted = False

running_animation = True

# ==========================

# BOX LOCATIONS

# ==========================

box_locations = {
(1, 3): "R",
(10, 3): "B",
(1, 8): "Y",
(10, 8): "N"
}

# ==========================

# GAME LOOP

# ==========================

running = True

while running:

    clock.tick(FPS)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_d:

                if not deleted:

                    deleted = True

                    new_grid = copy.deepcopy(grid)

                    r, c = DELETE_OBSTACLE

                    new_grid[r][c] = "."

                    (
                        current_path,
                        current_cost,
                        current_nodes,
                        current_segments
                    ) = calculate_full_route(
                        new_grid,
                        points
                    )

                    after_cost = current_cost

                    robot.reset(
                        points[0][1]
                    )

                    running_animation = True

    # ==========================
    # ROBOT MOVEMENT
    # ==========================

    if running_animation:

        robot.update(current_path)

        current_position = robot.position

        if current_position in box_locations:

            box_name = box_locations[current_position]

            if not robot.has_collected(box_name):

                robot.collect_box(box_name)

                assets["pickup_sound"].play()

            if robot.finished:

                running_animation = False

    # ==========================
    # DRAW
    # ==========================

    screen.fill(
        (8, 14, 24)
    )

    renderer.draw_path(
        screen,
        current_path
    )

    renderer.draw_grid(
        screen,
        before_grid if not deleted else new_grid,
        robot,
        assets
    )

    renderer.draw_sidebar(
        screen,
        current_cost,
        current_nodes,
        current_segments,
        before_cost,
        after_cost
    )

    pygame.display.flip()

pygame.quit()