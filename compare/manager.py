# compare/manager.py

from __future__ import annotations

from compare.runners import (
    run_astar_session,
    run_bfs_session,
    run_dijkstra_session,
)
from compare.session import SearchSession
from domain.enums import AlgorithmType


class ComparisonManager:
    def __init__(self, grid, start, goal):
        self.grid = grid
        self.start = start
        self.goal = goal

        self.sessions = {
            AlgorithmType.BFS: SearchSession(AlgorithmType.BFS),
            AlgorithmType.DIJKSTRA: SearchSession(AlgorithmType.DIJKSTRA),
            AlgorithmType.ASTAR: SearchSession(AlgorithmType.ASTAR),
        }

        self.is_running = True

        self._build_generators()

    def _build_generators(self):
        self.sessions[AlgorithmType.BFS].generator = run_bfs_session(
            self.grid,
            self.start,
            self.goal,
            self.sessions[AlgorithmType.BFS],
        )

        self.sessions[AlgorithmType.DIJKSTRA].generator = run_dijkstra_session(
            self.grid,
            self.start,
            self.goal,
            self.sessions[AlgorithmType.DIJKSTRA],
        )

        self.sessions[AlgorithmType.ASTAR].generator = run_astar_session(
            self.grid,
            self.start,
            self.goal,
            self.sessions[AlgorithmType.ASTAR],
        )

    def step(self, steps_per_frame: int):
        if not self.is_running:
            return

        execution_order = (
            AlgorithmType.BFS,
            AlgorithmType.DIJKSTRA,
            AlgorithmType.ASTAR,
        )

        for _ in range(steps_per_frame):
            any_active = False

            for algorithm_type in execution_order:
                session = self.sessions[algorithm_type]

                if session.finished:
                    continue

                any_active = True

                try:
                    next(session.generator)
                except StopIteration as result:
                    session.finished = True
                    session.found_path = bool(result.value)

            if not any_active or self._all_sessions_finished():
                self.is_running = False
                break

    def _all_sessions_finished(self):
        return all(session.finished for session in self.sessions.values())

    def has_visual_data(self):
        return any(
            session.open_nodes or session.closed_nodes or session.path_nodes
            for session in self.sessions.values()
        )

    def get_node_visual_state(self, algorithm_type, node):
        session = self.sessions[algorithm_type]

        if node in session.path_nodes:
            return "path"
        if node in session.closed_nodes:
            return "closed"
        if node in session.open_nodes:
            return "open"

        return None

    def build_summary(self):
        labels = []

        for algorithm_type in (
            AlgorithmType.BFS,
            AlgorithmType.DIJKSTRA,
            AlgorithmType.ASTAR,
        ):
            session = self.sessions[algorithm_type]
            result = "Found" if session.found_path else "No Path"
            labels.append(f"{algorithm_type.value}: {result}")

        return " | ".join(labels)