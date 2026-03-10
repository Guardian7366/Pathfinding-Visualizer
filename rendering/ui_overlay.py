# rendering/ui_overlay.py

import pygame

from app.config import (
    WINDOW_WIDTH,
    UI_TOP_HEIGHT,
    FONT_SIZE,
    SMALL_FONT_SIZE,
    TITLE_FONT_SIZE,
    UI_PADDING_X,
    UI_PADDING_TOP,
    UI_LINE_GAP,
)
from domain.enums import ExecutionMode
from rendering import colors


class UIOverlay:
    def __init__(self):
        self.title_font = pygame.font.SysFont("consolas", TITLE_FONT_SIZE, bold=True)
        self.font = pygame.font.SysFont("consolas", FONT_SIZE)
        self.small_font = pygame.font.SysFont("consolas", SMALL_FONT_SIZE)

    def draw(self, screen, state):
        self._draw_background(screen)

        current_y = UI_PADDING_TOP
        current_y = self._draw_title(screen, current_y)
        current_y = self._draw_top_row(screen, state, current_y)
        current_y = self._draw_controls(screen, current_y)
        current_y = self._draw_status(screen, state, current_y)

        if state.execution_mode == ExecutionMode.COMPARE:
            self._draw_compare_legend(screen, current_y)

    def _draw_background(self, screen):
        rect = pygame.Rect(0, 0, WINDOW_WIDTH, UI_TOP_HEIGHT)
        pygame.draw.rect(screen, colors.UI_BACKGROUND, rect)

        accent_rect = pygame.Rect(0, UI_TOP_HEIGHT - 4, WINDOW_WIDTH, 4)
        pygame.draw.rect(screen, colors.PANEL_ACCENT, accent_rect)

        pygame.draw.line(
            screen,
            colors.UI_BORDER,
            (0, UI_TOP_HEIGHT - 1),
            (WINDOW_WIDTH, UI_TOP_HEIGHT - 1),
            1,
        )

    def _draw_title(self, screen, y):
        title_surface = self.title_font.render(
            "Pathfinding Visualizer",
            True,
            colors.TEXT_PRIMARY,
        )
        screen.blit(title_surface, (UI_PADDING_X, y))
        return y + TITLE_FONT_SIZE + UI_LINE_GAP

    def _draw_top_row(self, screen, state, y):
        algorithm_text = f"Algo: {state.get_algorithm_label()}"
        exec_text = f"Run: {state.get_execution_label()}"
        speed_text = f"Speed: {state.simulation_steps_per_frame}"
        result_text = f"State: {state.last_result}"

        result_color = colors.TEXT_PRIMARY
        if state.last_result == "Found":
            result_color = colors.SUCCESS
        elif state.last_result == "No Path":
            result_color = colors.ERROR
        elif state.last_result == "Running":
            result_color = colors.TEXT_HIGHLIGHT
        elif state.last_result == "Compare Done":
            result_color = colors.SUCCESS

        items = [
            (algorithm_text, colors.TEXT_HIGHLIGHT),
            (exec_text, colors.TEXT_PRIMARY),
            (speed_text, colors.TEXT_PRIMARY),
            (result_text, result_color),
        ]

        x = UI_PADDING_X
        spacing = max(18, WINDOW_WIDTH // 40)

        for text, color in items:
            surface = self.font.render(text, True, color)
            screen.blit(surface, (x, y))
            x += surface.get_width() + spacing

        return y + FONT_SIZE + UI_LINE_GAP

    def _draw_controls(self, screen, y):
        line_1 = "1/2/3 single algo | 4 compare | S start | G goal | SPACE run"
        line_2 = "↑/↓ speed | C clear | R reset | Q quit"

        line_1_surface = self.small_font.render(line_1, True, colors.TEXT_MUTED)
        line_2_surface = self.small_font.render(line_2, True, colors.TEXT_MUTED)

        screen.blit(line_1_surface, (UI_PADDING_X, y))
        screen.blit(line_2_surface, (UI_PADDING_X, y + SMALL_FONT_SIZE + 2))

        return y + (SMALL_FONT_SIZE * 2) + UI_LINE_GAP + 2

    def _draw_status(self, screen, state, y):
        status_text = f"Status: {state.message}"[:90]
        status_surface = self.small_font.render(
            status_text,
            True,
            colors.TEXT_SECONDARY,
        )
        screen.blit(status_surface, (UI_PADDING_X, y))
        return y + SMALL_FONT_SIZE + UI_LINE_GAP

    def _draw_compare_legend(self, screen, y):
        label_surface = self.small_font.render(
            "Compare:",
            True,
            colors.TEXT_MUTED,
        )
        screen.blit(label_surface, (UI_PADDING_X, y))

        x = UI_PADDING_X + label_surface.get_width() + 14

        x = self._draw_legend_item(screen, x, y, "BFS", colors.COMPARE_BFS_PATH)
        x += 18
        x = self._draw_legend_item(screen, x, y, "Dijkstra", colors.COMPARE_DIJKSTRA_PATH)
        x += 18
        x = self._draw_legend_item(screen, x, y, "A*", colors.COMPARE_ASTAR_PATH)
        x += 24

        detail_text = "Layout: L=BFS | TR=Dijkstra | BR=A*"
        detail_surface = self.small_font.render(
            detail_text,
            True,
            colors.TEXT_MUTED,
        )

        if x + detail_surface.get_width() <= WINDOW_WIDTH - UI_PADDING_X:
            screen.blit(detail_surface, (x, y))
        else:
            # fallback seguro en ventanas más angostas
            second_line_y = y + SMALL_FONT_SIZE + 2
            compact_detail = "Layout: L=BFS | TR=Dijkstra | BR=A*"
            compact_surface = self.small_font.render(
                compact_detail,
                True,
                colors.TEXT_MUTED,
            )
            screen.blit(compact_surface, (UI_PADDING_X, second_line_y))

    def _draw_legend_item(self, screen, x, y, label, color):
        swatch_size = 14

        swatch_rect = pygame.Rect(x, y + 1, swatch_size, swatch_size)
        pygame.draw.rect(screen, color, swatch_rect, border_radius=2)
        pygame.draw.rect(screen, colors.UI_BORDER, swatch_rect, 1, border_radius=2)

        text_surface = self.small_font.render(label, True, colors.TEXT_SECONDARY)
        screen.blit(text_surface, (x + swatch_size + 8, y - 1))

        return x + swatch_size + 8 + text_surface.get_width()