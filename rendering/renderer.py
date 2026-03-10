# rendering/renderer.py

import pygame

from app.config import CELL_SIZE, GRID_HEIGHT, GRID_OFFSET_X, GRID_OFFSET_Y, GRID_WIDTH
from domain.enums import AlgorithmType, NodeState
from rendering import colors
from rendering.ui_overlay import UIOverlay


class Renderer:
    def __init__(self, screen):
        self.screen = screen
        self.ui_overlay = UIOverlay()

    def draw_grid_background(self):
        grid_rect = pygame.Rect(
            GRID_OFFSET_X,
            GRID_OFFSET_Y,
            GRID_WIDTH,
            GRID_HEIGHT,
        )
        pygame.draw.rect(self.screen, colors.EMPTY, grid_rect)
        pygame.draw.rect(self.screen, colors.UI_BORDER, grid_rect, 2)

    def draw_grid(self, grid):
        for row in grid.nodes:
            for node in row:
                self.draw_node(node)

    def draw_node(self, node):
        x = GRID_OFFSET_X + (node.col * CELL_SIZE)
        y = GRID_OFFSET_Y + (node.row * CELL_SIZE)

        rect = pygame.Rect(x, y, CELL_SIZE, CELL_SIZE)
        color = self.get_color(node.state)

        pygame.draw.rect(self.screen, color, rect)
        pygame.draw.rect(self.screen, colors.GRID_LINE, rect, 1)

    def draw_compare_overlay(self, compare_manager):
        for row in compare_manager.grid.nodes:
            for node in row:
                self.draw_compare_node(node, compare_manager)

    def draw_compare_node(self, node, compare_manager):
        if node.state in (NodeState.WALL, NodeState.START, NodeState.GOAL):
            return

        x = GRID_OFFSET_X + (node.col * CELL_SIZE)
        y = GRID_OFFSET_Y + (node.row * CELL_SIZE)

        bfs_state = compare_manager.get_node_visual_state(AlgorithmType.BFS, node)
        dijkstra_state = compare_manager.get_node_visual_state(AlgorithmType.DIJKSTRA, node)
        astar_state = compare_manager.get_node_visual_state(AlgorithmType.ASTAR, node)

        left_width = max(4, CELL_SIZE // 4)
        right_x = x + left_width + 1
        right_width = CELL_SIZE - left_width - 2
        top_height = max(4, CELL_SIZE // 2 - 1)
        bottom_y = y + top_height + 1
        bottom_height = CELL_SIZE - top_height - 2

        if bfs_state is not None:
            bfs_rect = pygame.Rect(x + 1, y + 1, left_width - 1, CELL_SIZE - 2)
            pygame.draw.rect(self.screen, self.get_compare_color(AlgorithmType.BFS, bfs_state), bfs_rect)

        if dijkstra_state is not None:
            dijkstra_rect = pygame.Rect(right_x, y + 1, right_width, top_height)
            pygame.draw.rect(
                self.screen,
                self.get_compare_color(AlgorithmType.DIJKSTRA, dijkstra_state),
                dijkstra_rect,
            )

        if astar_state is not None:
            astar_rect = pygame.Rect(right_x, bottom_y, right_width, bottom_height)
            pygame.draw.rect(
                self.screen,
                self.get_compare_color(AlgorithmType.ASTAR, astar_state),
                astar_rect,
            )

    def get_compare_color(self, algorithm_type, visual_state):
        if algorithm_type == AlgorithmType.BFS:
            if visual_state == "open":
                return colors.COMPARE_BFS_OPEN
            if visual_state == "closed":
                return colors.COMPARE_BFS_CLOSED
            return colors.COMPARE_BFS_PATH

        if algorithm_type == AlgorithmType.DIJKSTRA:
            if visual_state == "open":
                return colors.COMPARE_DIJKSTRA_OPEN
            if visual_state == "closed":
                return colors.COMPARE_DIJKSTRA_CLOSED
            return colors.COMPARE_DIJKSTRA_PATH

        if algorithm_type == AlgorithmType.ASTAR:
            if visual_state == "open":
                return colors.COMPARE_ASTAR_OPEN
            if visual_state == "closed":
                return colors.COMPARE_ASTAR_CLOSED
            return colors.COMPARE_ASTAR_PATH

        return colors.EMPTY

    def get_color(self, state):
        if state == NodeState.EMPTY:
            return colors.EMPTY
        if state == NodeState.WALL:
            return colors.WALL
        if state == NodeState.START:
            return colors.START
        if state == NodeState.GOAL:
            return colors.GOAL
        if state == NodeState.OPEN:
            return colors.OPEN
        if state == NodeState.CLOSED:
            return colors.CLOSED
        if state == NodeState.PATH:
            return colors.PATH
        return colors.EMPTY

    def render(self, state):
        self.screen.fill(colors.BACKGROUND)
        self.ui_overlay.draw(self.screen, state)
        self.draw_grid_background()
        self.draw_grid(state.grid)

        if state.compare_manager is not None and state.compare_manager.has_visual_data():
            self.draw_compare_overlay(state.compare_manager)

        pygame.display.flip()