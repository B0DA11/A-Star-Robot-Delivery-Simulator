import heapq


def heuristic(start, goal):
    """
    Manhattan Distance
    """
    return abs(start[0] - goal[0]) + abs(start[1] - goal[1])


def astar(grid, start, goal):
    """
    Returns:
        path
        cost
        nodes_expanded
    """

    rows = len(grid)
    cols = len(grid[0])

    pq = []

    heapq.heappush(
        pq,
        (
            heuristic(start, goal),
            start,
            [start],
            0
        )
    )

    visited = set()

    nodes_expanded = 0

    while pq:

        f, current, path, g = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        nodes_expanded += 1

        if current == goal:
            return path, g, nodes_expanded

        directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1)
        ]

        for dx, dy in directions:

            nx = current[0] + dx
            ny = current[1] + dy

            if 0 <= nx < rows and 0 <= ny < cols:

                if grid[nx][ny] != "W":

                    new_g = g + 1

                    new_f = (
                        new_g
                        + heuristic((nx, ny), goal)
                    )

                    heapq.heappush(
                        pq,
                        (
                            new_f,
                            (nx, ny),
                            path + [(nx, ny)],
                            new_g
                        )
                    )

    return None, float("inf"), nodes_expanded


def calculate_full_route(grid, points):
    """
    Calculates all segments

    Returns:
        full_path
        total_cost
        total_nodes
        segment_data
    """

    full_path = []

    total_cost = 0

    total_nodes = 0

    segment_data = []

    for i in range(len(points) - 1):

        start_name, start = points[i]

        goal_name, goal = points[i + 1]

        path, cost, nodes = astar(
            grid,
            start,
            goal
        )

        if path is None:
            continue

        full_path.extend(path)

        total_cost += cost

        total_nodes += nodes

        segment_data.append(
            {
                "segment": f"{start_name} → {goal_name}",
                "cost": cost,
                "nodes": nodes
            }
        )

    return (
        full_path,
        total_cost,
        total_nodes,
        segment_data
    )