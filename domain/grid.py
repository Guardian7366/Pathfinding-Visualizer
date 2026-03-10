# domain/grid.py

from app.config import GRID_ROWS, GRID_COLS, CELL_SIZE, GRID_OFFSET_X, GRID_OFFSET_Y
from domain.node import Node


class Grid:
    def __init__(self):
        self.rows = GRID_ROWS
        self.cols = GRID_COLS

        self.nodes = [
            [Node(row, col) for col in range(self.cols)]
            for row in range(self.rows)
        ]

    def get_node(self, row, col):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.nodes[row][col]
        return None

    def get_neighbors(self, node):
        neighbors = []

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1),
        ]

        for dr, dc in directions:
            neighbor = self.get_node(node.row + dr, node.col + dc)
            if neighbor and neighbor.is_walkable():
                neighbors.append(neighbor)

        return neighbors

    def get_node_from_pixel(self, x, y):
        adjusted_x = x - GRID_OFFSET_X
        adjusted_y = y - GRID_OFFSET_Y

        if adjusted_x < 0 or adjusted_y < 0:
            return None

        col = adjusted_x // CELL_SIZE
        row = adjusted_y // CELL_SIZE

        return self.get_node(row, col)

    def clear_search_states(self):
        for row in self.nodes:
            for node in row:
                node.reset_search_state()

    def clear_all(self):
        for row in self.nodes:
            for node in row:
                node.reset_full()