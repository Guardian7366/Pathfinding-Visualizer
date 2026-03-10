# domain/enums.py

from enum import Enum


class NodeState(Enum):
    EMPTY = 0
    WALL = 1
    START = 2
    GOAL = 3
    OPEN = 4
    CLOSED = 5
    PATH = 6


class AlgorithmType(Enum):
    BFS = "BFS"
    DIJKSTRA = "Dijkstra"
    ASTAR = "A*"


class ExecutionMode(Enum):
    SINGLE = "Single"
    COMPARE = "Compare"