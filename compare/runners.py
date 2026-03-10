# compare/runners.py

from __future__ import annotations

import heapq
from collections import deque
from itertools import count

from services.heuristics import manhattan_distance


def reconstruct_session_path(session, start, goal):
    current = session.parents.get(goal)

    while current is not None and current is not start:
        session.path_nodes.add(current)
        yield
        current = session.parents.get(current)


def run_bfs_session(grid, start, goal, session):
    queue = deque([start])
    visited = {start}

    session.parents[start] = None

    while queue:
        current = queue.popleft()

        session.open_nodes.discard(current)

        if current is not start and current is not goal:
            session.closed_nodes.add(current)

        yield

        if current is goal:
            for _ in reconstruct_session_path(session, start, goal):
                yield
            return True

        for neighbor in grid.get_neighbors(current):
            if neighbor in visited:
                continue

            visited.add(neighbor)
            session.parents[neighbor] = current
            queue.append(neighbor)

            if neighbor is not start and neighbor is not goal:
                session.open_nodes.add(neighbor)

            yield

    return False


def run_dijkstra_session(grid, start, goal, session):
    priority_queue = []
    tie_breaker = count()

    session.distances[start] = 0
    session.parents[start] = None

    heapq.heappush(priority_queue, (0, next(tie_breaker), start))

    visited = set()

    while priority_queue:
        current_distance, _, current = heapq.heappop(priority_queue)

        if current in visited:
            continue

        visited.add(current)
        session.open_nodes.discard(current)

        if current is not start and current is not goal:
            session.closed_nodes.add(current)

        yield

        if current is goal:
            for _ in reconstruct_session_path(session, start, goal):
                yield
            return True

        for neighbor in grid.get_neighbors(current):
            if neighbor in visited:
                continue

            new_distance = current_distance + 1

            best_known = session.distances.get(neighbor, float("inf"))
            if new_distance < best_known:
                session.distances[neighbor] = new_distance
                session.parents[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_distance, next(tie_breaker), neighbor),
                )

                if neighbor is not start and neighbor is not goal:
                    session.open_nodes.add(neighbor)

                yield

    return False


def run_astar_session(grid, start, goal, session):
    open_heap = []
    tie_breaker = count()

    session.g_costs[start] = 0
    session.h_costs[start] = manhattan_distance(start, goal)
    session.f_costs[start] = session.g_costs[start] + session.h_costs[start]
    session.parents[start] = None

    heapq.heappush(
        open_heap,
        (session.f_costs[start], next(tie_breaker), start),
    )

    closed_set = set()

    while open_heap:
        _, _, current = heapq.heappop(open_heap)

        if current in closed_set:
            continue

        closed_set.add(current)
        session.open_nodes.discard(current)

        if current is not start and current is not goal:
            session.closed_nodes.add(current)

        yield

        if current is goal:
            for _ in reconstruct_session_path(session, start, goal):
                yield
            return True

        current_g_cost = session.g_costs.get(current, float("inf"))

        for neighbor in grid.get_neighbors(current):
            if neighbor in closed_set:
                continue

            tentative_g_cost = current_g_cost + 1
            known_g_cost = session.g_costs.get(neighbor, float("inf"))

            if tentative_g_cost < known_g_cost:
                session.parents[neighbor] = current
                session.g_costs[neighbor] = tentative_g_cost
                session.h_costs[neighbor] = manhattan_distance(neighbor, goal)
                session.f_costs[neighbor] = (
                    session.g_costs[neighbor] + session.h_costs[neighbor]
                )

                heapq.heappush(
                    open_heap,
                    (session.f_costs[neighbor], next(tie_breaker), neighbor),
                )

                if neighbor is not start and neighbor is not goal:
                    session.open_nodes.add(neighbor)

                yield

    return False