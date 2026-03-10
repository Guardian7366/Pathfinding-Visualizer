# algorithms/dijkstra.py

import heapq
from itertools import count

from algorithms.base import PathfindingAlgorithm
from domain.enums import NodeState
from services.path_reconstruction import reconstruct_path


class DijkstraAlgorithm(PathfindingAlgorithm):
    def run(self, grid, start, goal):
        priority_queue = []
        tie_breaker = count()

        start.distance = 0
        start.parent = None

        heapq.heappush(priority_queue, (0, next(tie_breaker), start))

        visited = set()

        while priority_queue:
            current_distance, _, current = heapq.heappop(priority_queue)

            if current in visited:
                continue

            visited.add(current)

            if current is not start and current is not goal:
                current.state = NodeState.CLOSED

            yield

            if current is goal:
                for _ in reconstruct_path(goal):
                    yield
                return True

            for neighbor in grid.get_neighbors(current):
                if neighbor in visited:
                    continue

                new_distance = current_distance + 1

                if new_distance < neighbor.distance:
                    neighbor.distance = new_distance
                    neighbor.parent = current

                    heapq.heappush(
                        priority_queue,
                        (new_distance, next(tie_breaker), neighbor),
                    )

                    if neighbor is not start and neighbor is not goal:
                        neighbor.state = NodeState.OPEN

                    yield

        return False