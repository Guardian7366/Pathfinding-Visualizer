# app/config.py

import pygame

GRID_ROWS = 40
GRID_COLS = 40

FPS = 60
WINDOW_TITLE = "Pathfinding Algorithm Visualizer"

SIMULATION_STEPS_PER_FRAME_DEFAULT = 1
SIMULATION_STEPS_PER_FRAME_MIN = 1
SIMULATION_STEPS_PER_FRAME_MAX = 12

MIN_CELL_SIZE = 14
MAX_CELL_SIZE = 28

MAX_WINDOW_WIDTH_RATIO = 0.82
MAX_WINDOW_HEIGHT_RATIO = 0.88

_PRELIMINARY_UI_HEIGHT = 170


def _get_display_size():
    display_w = 1366
    display_h = 768

    try:
        if not pygame.display.get_init():
            pygame.display.init()

        info = pygame.display.Info()

        if info.current_w > 0 and info.current_h > 0:
            display_w = info.current_w
            display_h = info.current_h
    except pygame.error:
        pass

    return display_w, display_h


DISPLAY_WIDTH, DISPLAY_HEIGHT = _get_display_size()

MAX_WINDOW_WIDTH = int(DISPLAY_WIDTH * MAX_WINDOW_WIDTH_RATIO)
MAX_WINDOW_HEIGHT = int(DISPLAY_HEIGHT * MAX_WINDOW_HEIGHT_RATIO)

CELL_SIZE = min(
    MAX_WINDOW_WIDTH // GRID_COLS,
    (MAX_WINDOW_HEIGHT - _PRELIMINARY_UI_HEIGHT) // GRID_ROWS,
)

CELL_SIZE = max(MIN_CELL_SIZE, min(MAX_CELL_SIZE, CELL_SIZE))

GRID_WIDTH = GRID_COLS * CELL_SIZE
GRID_HEIGHT = GRID_ROWS * CELL_SIZE

FONT_SIZE = max(16, round(CELL_SIZE * 0.85))
SMALL_FONT_SIZE = max(13, round(CELL_SIZE * 0.65))
TITLE_FONT_SIZE = max(18, round(CELL_SIZE * 0.95))

UI_PADDING_X = max(14, CELL_SIZE // 2)
UI_PADDING_TOP = max(8, CELL_SIZE // 3)
UI_LINE_GAP = max(4, CELL_SIZE // 4)

# 5 líneas de overlay:
# 1) title
# 2) top info
# 3) controls line 1
# 4) controls line 2
# 5) status
# + legend compare opcional integrada sin romper layout
UI_TOP_HEIGHT = (
    UI_PADDING_TOP
    + TITLE_FONT_SIZE
    + UI_LINE_GAP
    + FONT_SIZE
    + UI_LINE_GAP
    + SMALL_FONT_SIZE
    + UI_LINE_GAP
    + SMALL_FONT_SIZE
    + UI_LINE_GAP
    + SMALL_FONT_SIZE
    + UI_PADDING_TOP
    + 10
)

WINDOW_WIDTH = GRID_WIDTH
WINDOW_HEIGHT = UI_TOP_HEIGHT + GRID_HEIGHT

GRID_OFFSET_X = 0
GRID_OFFSET_Y = UI_TOP_HEIGHT