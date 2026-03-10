# algorithms/base.py

from abc import ABC, abstractmethod


class PathfindingAlgorithm(ABC):
    @abstractmethod
    def run(self, grid, start, goal):
        raise NotImplementedError