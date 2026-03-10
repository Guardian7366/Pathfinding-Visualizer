# app/state.py

from algorithms.astar import AStarAlgorithm
from algorithms.bfs import BFSAlgorithm
from algorithms.dijkstra import DijkstraAlgorithm
from app.config import (
    SIMULATION_STEPS_PER_FRAME_DEFAULT,
    SIMULATION_STEPS_PER_FRAME_MAX,
    SIMULATION_STEPS_PER_FRAME_MIN,
)
from compare.manager import ComparisonManager
from domain.enums import AlgorithmType, ExecutionMode, NodeState
from domain.grid import Grid


class AppState:
    def __init__(self):
        self.grid = Grid()

        self.start_node = None
        self.goal_node = None

        self.selected_algorithm = AlgorithmType.ASTAR
        self.execution_mode = ExecutionMode.SINGLE

        self.running_algorithm = False
        self.algorithm_generator = None
        self.compare_manager = None

        self.placement_mode = None

        self.message = "Ready. Place START and GOAL, then press SPACE."
        self.last_result = "Idle"

        self.simulation_steps_per_frame = SIMULATION_STEPS_PER_FRAME_DEFAULT

    def clear_all(self):
        self.grid.clear_all()
        self.start_node = None
        self.goal_node = None
        self.running_algorithm = False
        self.algorithm_generator = None
        self.compare_manager = None
        self.placement_mode = None
        self.last_result = "Idle"
        self.message = "Grid cleared."

    def clear_search_only(self):
        self.grid.clear_search_states()

        if self.start_node is not None:
            self.start_node.state = NodeState.START
            self.start_node.parent = None

        if self.goal_node is not None:
            self.goal_node.state = NodeState.GOAL
            self.goal_node.parent = None

        self.running_algorithm = False
        self.algorithm_generator = None
        self.compare_manager = None
        self.last_result = "Idle"
        self.message = "Search state cleared."

    def prepare_search(self):
        self.grid.clear_search_states()

        if self.start_node is not None:
            self.start_node.state = NodeState.START
            self.start_node.parent = None

        if self.goal_node is not None:
            self.goal_node.state = NodeState.GOAL
            self.goal_node.parent = None

        self.algorithm_generator = None
        self.compare_manager = None
        self.last_result = "Running"

    def create_algorithm(self):
        if self.selected_algorithm == AlgorithmType.BFS:
            return BFSAlgorithm()

        if self.selected_algorithm == AlgorithmType.DIJKSTRA:
            return DijkstraAlgorithm()

        if self.selected_algorithm == AlgorithmType.ASTAR:
            return AStarAlgorithm()

        return BFSAlgorithm()

    def start_single_search(self):
        self.prepare_search()

        algorithm = self.create_algorithm()
        self.algorithm_generator = algorithm.run(
            self.grid,
            self.start_node,
            self.goal_node,
        )

        self.compare_manager = None
        self.running_algorithm = True
        self.placement_mode = None
        self.message = f"Running {self.selected_algorithm.value}..."

    def start_compare_search(self):
        self.prepare_search()

        self.compare_manager = ComparisonManager(
            self.grid,
            self.start_node,
            self.goal_node,
        )

        self.algorithm_generator = None
        self.running_algorithm = True
        self.placement_mode = None
        self.message = "Running comparison: BFS vs Dijkstra vs A*"

    def toggle_execution_mode(self):
        if self.running_algorithm:
            return

        if self.execution_mode == ExecutionMode.SINGLE:
            self.execution_mode = ExecutionMode.COMPARE
            self.message = "Execution mode: COMPARE"
        else:
            self.execution_mode = ExecutionMode.SINGLE
            self.message = "Execution mode: SINGLE"

    def increase_speed(self):
        if self.simulation_steps_per_frame < SIMULATION_STEPS_PER_FRAME_MAX:
            self.simulation_steps_per_frame += 1
            self.message = f"Simulation speed: {self.simulation_steps_per_frame}"
        else:
            self.message = "Simulation speed is already at maximum."

    def decrease_speed(self):
        if self.simulation_steps_per_frame > SIMULATION_STEPS_PER_FRAME_MIN:
            self.simulation_steps_per_frame -= 1
            self.message = f"Simulation speed: {self.simulation_steps_per_frame}"
        else:
            self.message = "Simulation speed is already at minimum."

    def get_mode_label(self):
        if self.running_algorithm:
            return "RUNNING"

        if self.placement_mode == "start":
            return "PLACE START"

        if self.placement_mode == "goal":
            return "PLACE GOAL"

        return "EDIT"

    def get_execution_label(self):
        return self.execution_mode.value.upper()

    def get_algorithm_label(self):
        if self.execution_mode == ExecutionMode.COMPARE:
            return "ALL"
        return self.selected_algorithm.value