# domain/node.py

from domain.enums import NodeState


class Node:
    def __init__(self, row: int, col: int):
        self.row = row
        self.col = col

        self.state = NodeState.EMPTY

        # pathfinding data
        self.g_cost = float("inf")
        self.h_cost = 0
        self.f_cost = float("inf")
        self.distance = float("inf")

        self.parent = None

    def position(self):
        return self.row, self.col

    def is_walkable(self):
        return self.state != NodeState.WALL

    def reset_search_state(self):
        self.g_cost = float("inf")
        self.h_cost = 0
        self.f_cost = float("inf")
        self.distance = float("inf")
        self.parent = None

        if self.state in (
            NodeState.OPEN,
            NodeState.CLOSED,
            NodeState.PATH,
        ):
            self.state = NodeState.EMPTY

    def reset_full(self):
        self.state = NodeState.EMPTY
        self.reset_search_state()