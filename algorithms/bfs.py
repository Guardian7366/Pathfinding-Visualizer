# algorithms/bfs.py

from collections import deque

from algorithms.base import PathfindingAlgorithm
from domain.enums import NodeState
from services.path_reconstruction import reconstruct_path


class BFSAlgorithm(PathfindingAlgorithm):
    def run(self, grid, start, goal):
        queue = deque([start])
        visited = {start}

        start.parent = None

        while queue:
            current = queue.popleft()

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

                visited.add(neighbor)
                neighbor.parent = current
                queue.append(neighbor)

                if neighbor is not start and neighbor is not goal:
                    neighbor.state = NodeState.OPEN

                yield

        return False