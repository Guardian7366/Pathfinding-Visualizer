# algorithms/astar.py

import heapq
from itertools import count

from algorithms.base import PathfindingAlgorithm
from domain.enums import NodeState
from services.heuristics import manhattan_distance
from services.path_reconstruction import reconstruct_path


class AStarAlgorithm(PathfindingAlgorithm):
    def run(self, grid, start, goal):
        open_heap = []
        tie_breaker = count()

        start.g_cost = 0
        start.h_cost = manhattan_distance(start, goal)
        start.f_cost = start.g_cost + start.h_cost
        start.parent = None

        heapq.heappush(
            open_heap,
            (start.f_cost, next(tie_breaker), start),
        )

        closed_set = set()

        while open_heap:
            _, _, current = heapq.heappop(open_heap)

            if current in closed_set:
                continue

            closed_set.add(current)

            if current is not start and current is not goal:
                current.state = NodeState.CLOSED

            yield

            if current is goal:
                for _ in reconstruct_path(goal):
                    yield
                return True

            for neighbor in grid.get_neighbors(current):
                if neighbor in closed_set:
                    continue

                tentative_g_cost = current.g_cost + 1

                if tentative_g_cost < neighbor.g_cost:
                    neighbor.parent = current
                    neighbor.g_cost = tentative_g_cost
                    neighbor.h_cost = manhattan_distance(neighbor, goal)
                    neighbor.f_cost = neighbor.g_cost + neighbor.h_cost

                    heapq.heappush(
                        open_heap,
                        (neighbor.f_cost, next(tie_breaker), neighbor),
                    )

                    if neighbor is not start and neighbor is not goal:
                        neighbor.state = NodeState.OPEN

                    yield

        return False