# Pathfinding Visualizer

Interactive pathfinding algorithm visualizer built with **Python** and **Pygame**, designed to demonstrate how classical search algorithms explore grid-based environments and discover optimal paths in real time.

## Overview

Pathfinding Visualizer is an interactive desktop application that allows users to create grid environments, place start and goal nodes, draw obstacles, and visualize how different algorithms explore the grid step by step until a valid path is found.

This project focuses on both **algorithmic clarity** and **clean software architecture**, making it suitable as an educational tool and as a professional portfolio project.

## Implemented Algorithms

- Breadth-First Search (BFS)
- Dijkstra's Algorithm
- A* Search

## Features

- Interactive grid environment
- Place start and goal nodes
- Draw and remove walls (obstacles)
- Step-by-step algorithm visualization
- Color-coded exploration and path reconstruction
- Visual legend for better algorithm understanding
- Clean and modular architecture
- UI improvements for better screen adaptation

## Tech Stack

- Python
- Pygame

## How to Run

### Clone the repository

```bash
git https://github.com/Guardian7366/Pathfinding-Visualizer.git
cd Pathfinding-Visualizer

Create a virtual environment
python -m venv .venv

Activate environment (Windows)
.venv\Scripts\activate

Install dependencies
pip install -r requirements.txt

Run the project
python main.py