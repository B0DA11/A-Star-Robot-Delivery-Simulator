import pygame
import robot

CELL_SIZE = 60

class Renderer:
    def __init__(self):

        self.title_font = pygame.font.SysFont(
            "arial",
            28,
            bold=True
        )

        self.font = pygame.font.SysFont(
            "arial",
            22
        )

        self.small_font = pygame.font.SysFont(
            "arial",
            18
        )

    def draw_grid(
        self,
        screen,
        grid,
        robot,
        assets
    ):

        rows = len(grid)
        cols = len(grid[0])

        for r in range(rows):

            for c in range(cols):

                x = c * CELL_SIZE
                y = r * CELL_SIZE

                cell = grid[r][c]

                screen.blit(
                    assets["floor"],
                    (x, y)
                )

                pygame.draw.rect(
                    screen,
                    (55, 65, 85),
                    (x, y, CELL_SIZE, CELL_SIZE),
                    1
                )

                if cell == "W":

                    screen.blit(
                        assets["wall"],
                        (x, y)
                )


                elif cell == "R":

                    if robot.has_collected("R"):

                        screen.blit(
                            assets["checked"],
                            (x, y)
                        )

                    else:

                        screen.blit(
                            assets["red_box"],
                            (x, y)
                    )

                elif cell == "B":

                    if robot.has_collected("B"):

                        screen.blit(
                            assets["checked"],
                            (x, y)
                        )

                    else:

                        screen.blit(
                            assets["blue_box"],
                            (x, y)
                        )

                elif cell == "Y":

                    if robot.has_collected("Y"):

                        screen.blit(
                            assets["checked"],
                            (x, y)
                        )

                    else:

                        screen.blit(
                            assets["yellow_box"],
                            (x, y)
                        )

                elif cell == "N":

                    if robot.has_collected("N"):

                        screen.blit(
                            assets["checked"],
                            (x, y)
                        )

                    else:

                        screen.blit(
                            assets["green_box"],
                            (x, y)
                        )

                elif cell == "G":

                    screen.blit(
                        assets["goal"],
                        (x, y)
                    )

        rx = robot.position[1] * CELL_SIZE
        ry = robot.position[0] * CELL_SIZE

        screen.blit(
            assets["robot"],
            (rx, ry)
        )

    def draw_path(self, screen, path):

        for row, col in path:

            pygame.draw.circle(
                screen,
                (255, 220, 50),
                (
                    col * CELL_SIZE + CELL_SIZE // 2,
                    row * CELL_SIZE + CELL_SIZE // 2
                ),
                4
            )

    def draw_sidebar(
        self,
        screen,
        total_cost,
        total_nodes,
        segment_data,
        before_cost=None,
        after_cost=None
    ):

        panel_x = 740

        pygame.draw.rect(
            screen,
            (16, 22, 35),
            (725, 5, 300, 700),
            border_radius=18
        )

        pygame.draw.rect(
            screen,
            (40, 55, 85),
            (725, 5, 300, 700),
            width=2,
            border_radius=18
        )

        title = self.title_font.render(
            "Statistics",
            True,
            (255, 210, 80)
        )

        screen.blit(
            title,
            (740, 25)
        )

        y = 80

        stats = [
            f"Total Cost : {total_cost}",
            f"Nodes Expanded : {total_nodes}"
        ]

        if before_cost is not None:

            stats.append(
                f"Before Delete : {before_cost}"
            )

        if after_cost is not None:

            stats.append(
                f"After Delete : {after_cost}"
            )

            stats.append(
                f"Difference : {before_cost - after_cost}"
            )

        for item in stats:

            txt = self.font.render(
                item,
                True,
                (220, 220, 220)
            )

            screen.blit(
                txt,
                (740, y)
            )

            y += 40

        pygame.draw.line(
            screen,
            (55, 70, 95),
            (740, y + 10),
            (1000, y + 10),
            1
        )

        y += 40

        seg_title = self.title_font.render(
            "Path Segments",
            True,
            (255, 210, 80)
        )

        screen.blit(
            seg_title,
            (740, y)
        )

        y += 50

        for seg in segment_data:

            seg_name = self.font.render(
                seg["segment"],
                True,
                (235, 235, 235)
            )

            screen.blit(
                seg_name,
                (740, y)
            )

            y += 24

            seg_cost = self.small_font.render(
                f"Cost : {seg['cost']}",
                True,
                (120, 220, 120)
            )

            screen.blit(
                seg_cost,
                (755, y)
            )

            y += 32

        pygame.draw.rect(
            screen,
            (22, 30, 45),
            (760, 600, 220, 60),
            border_radius=12
        )

        hint = self.small_font.render(
            "Press D to delete obstacle",
            True,
            (220, 220, 220)
        )

        screen.blit(
            hint,
            (780, 620)
        )