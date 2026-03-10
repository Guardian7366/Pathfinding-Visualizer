# services/path_reconstruction.py

from domain.enums import NodeState


def reconstruct_path(goal_node):
    current = goal_node.parent

    while current is not None and current.parent is not None:
        current.state = NodeState.PATH
        yield current
        current = current.parent