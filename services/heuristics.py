# services/heuristics.py

def manhattan_distance(node_a, node_b) -> int:
    return abs(node_a.row - node_b.row) + abs(node_a.col - node_b.col)