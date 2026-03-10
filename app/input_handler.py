# app/input_handler.py

import pygame

from domain.enums import AlgorithmType, ExecutionMode, NodeState


class InputHandler:
    def handle_event(self, event, state):
        if event.type == pygame.KEYDOWN:
            return self._handle_keydown(event, state)

        if state.running_algorithm:
            return None

        if event.type == pygame.MOUSEBUTTONDOWN:
            self._handle_mouse_down(event, state)
            return None

        if event.type == pygame.MOUSEMOTION:
            self._handle_mouse_drag(event, state)

        return None

    def _handle_keydown(self, event, state):
        if event.key == pygame.K_q:
            return "quit"

        if event.key == pygame.K_1:
            state.selected_algorithm = AlgorithmType.BFS
            state.message = "Selected algorithm: BFS"
            return None

        if event.key == pygame.K_2:
            state.selected_algorithm = AlgorithmType.DIJKSTRA
            state.message = "Selected algorithm: Dijkstra"
            return None

        if event.key == pygame.K_3:
            state.selected_algorithm = AlgorithmType.ASTAR
            state.message = "Selected algorithm: A*"
            return None

        if event.key == pygame.K_4:
            state.toggle_execution_mode()
            return None

        if event.key == pygame.K_s:
            state.placement_mode = "start"
            state.message = "Placement mode: START"
            return None

        if event.key == pygame.K_g:
            state.placement_mode = "goal"
            state.message = "Placement mode: GOAL"
            return None

        if event.key == pygame.K_c:
            state.clear_all()
            return None

        if event.key == pygame.K_r:
            state.clear_search_only()
            return None

        if event.key == pygame.K_ESCAPE:
            state.placement_mode = None
            state.message = "Placement mode cleared."
            return None

        if event.key == pygame.K_UP:
            state.increase_speed()
            return None

        if event.key == pygame.K_DOWN:
            state.decrease_speed()
            return None

        if event.key == pygame.K_SPACE:
            self._start_search(state)

        return None

    def _start_search(self, state):
        if state.running_algorithm:
            return

        if state.start_node is None or state.goal_node is None:
            state.message = "You must place both START and GOAL before running."
            return

        if state.execution_mode == ExecutionMode.COMPARE:
            state.start_compare_search()
            return

        state.start_single_search()

    def _handle_mouse_down(self, event, state):
        node = self._get_node_from_event(event, state)
        if node is None:
            return

        if event.button == 1:
            self._handle_left_click(node, state)
            return

        if event.button == 3:
            self._handle_right_click(node, state)

    def _handle_mouse_drag(self, event, state):
        if state.placement_mode is not None:
            return

        node = self._get_node_from_event(event, state)
        if node is None:
            return

        left_pressed, _, right_pressed = event.buttons

        if left_pressed:
            self._paint_wall(node, state)
            return

        if right_pressed:
            self._erase_node(node, state)

    def _get_node_from_event(self, event, state):
        mouse_x, mouse_y = event.pos
        return state.grid.get_node_from_pixel(mouse_x, mouse_y)

    def _handle_left_click(self, node, state):
        if state.placement_mode == "start":
            self._place_start(node, state)
            return

        if state.placement_mode == "goal":
            self._place_goal(node, state)
            return

        self._paint_wall(node, state)

    def _handle_right_click(self, node, state):
        self._erase_node(node, state)

    def _paint_wall(self, node, state):
        if node is state.start_node or node is state.goal_node:
            return

        if node.state != NodeState.WALL:
            node.state = NodeState.WALL
            state.message = "Editing walls..."

    def _erase_node(self, node, state):
        if node is state.start_node:
            state.start_node = None
            node.reset_full()
            state.message = "Start removed."
            return

        if node is state.goal_node:
            state.goal_node = None
            node.reset_full()
            state.message = "Goal removed."
            return

        if node.state != NodeState.EMPTY:
            node.reset_full()
            state.message = "Erasing cells..."

    def _place_start(self, node, state):
        if node is state.goal_node:
            return

        if state.start_node is not None:
            state.start_node.state = NodeState.EMPTY
            state.start_node.parent = None

        if node.state == NodeState.WALL:
            node.state = NodeState.EMPTY

        state.start_node = node
        node.state = NodeState.START
        node.parent = None
        state.placement_mode = None
        state.message = "Start placed."

    def _place_goal(self, node, state):
        if node is state.start_node:
            return

        if state.goal_node is not None:
            state.goal_node.state = NodeState.EMPTY
            state.goal_node.parent = None

        if node.state == NodeState.WALL:
            node.state = NodeState.EMPTY

        state.goal_node = node
        node.state = NodeState.GOAL
        node.parent = None
        state.placement_mode = None
        state.message = "Goal placed."