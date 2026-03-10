# compare/session.py

from __future__ import annotations

from dataclasses import dataclass, field

from domain.enums import AlgorithmType


@dataclass
class SearchSession:
    algorithm_type: AlgorithmType

    generator: object | None = None

    open_nodes: set = field(default_factory=set)
    closed_nodes: set = field(default_factory=set)
    path_nodes: set = field(default_factory=set)

    parents: dict = field(default_factory=dict)
    distances: dict = field(default_factory=dict)
    g_costs: dict = field(default_factory=dict)
    h_costs: dict = field(default_factory=dict)
    f_costs: dict = field(default_factory=dict)

    finished: bool = False
    found_path: bool = False