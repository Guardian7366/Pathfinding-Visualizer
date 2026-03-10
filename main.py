# main.py

import pygame

from app.config import WINDOW_WIDTH, WINDOW_HEIGHT, FPS, WINDOW_TITLE
from app.input_handler import InputHandler
from app.state import AppState
from rendering.renderer import Renderer


def advance_algorithm(state):
    if not state.running_algorithm:
        return

    if state.compare_manager is not None:
        state.compare_manager.step(state.simulation_steps_per_frame)

        if not state.compare_manager.is_running:
            state.running_algorithm = False
            state.algorithm_generator = None
            state.last_result = "Compare Done"
            state.message = state.compare_manager.build_summary()

        return

    if state.algorithm_generator is None:
        return

    steps_to_run = state.simulation_steps_per_frame

    for _ in range(steps_to_run):
        if not state.running_algorithm or state.algorithm_generator is None:
            break

        try:
            next(state.algorithm_generator)
        except StopIteration as result:
            found_path = bool(result.value)

            state.running_algorithm = False
            state.algorithm_generator = None

            if found_path:
                state.last_result = "Found"
                state.message = "Path found successfully."
            else:
                state.last_result = "No Path"
                state.message = "No path found."

            break


def main():
    pygame.init()

    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)

    clock = pygame.time.Clock()

    state = AppState()
    renderer = Renderer(screen)
    input_handler = InputHandler()

    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                continue

            action = input_handler.handle_event(event, state)
            if action == "quit":
                running = False
                continue

        advance_algorithm(state)
        renderer.render(state)

    pygame.quit()


if __name__ == "__main__":
    main()