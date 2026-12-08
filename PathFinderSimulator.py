import heapq
import random
import time
from collections import deque

import pygame

pygame.init()

ROWS = COLS = 20
CELL = 30
GRID_X, GRID_Y = 24, 76
GRID_SIZE = COLS * CELL
WIDTH, HEIGHT = 930, 730
PANEL_X = 650
FPS = 60

BG = (15, 23, 42)
PANEL = (30, 41, 59)
EMPTY = (226, 232, 240)
GRID_LINE = (180, 192, 206)
WALL = (51, 65, 85)
START = (34, 197, 94)
END = (239, 68, 68)
VISITED = (96, 165, 250)
FRONTIER = (125, 211, 252)
PATH = (250, 204, 21)
WHITE = (248, 250, 252)
MUTED = (148, 163, 184)
ACCENT = (56, 189, 248)
BUTTON = (51, 65, 85)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pathfinder")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 18)
small_font = pygame.font.SysFont("arial", 15)
title_font = pygame.font.SysFont("arial", 30, bold=True)
heading_font = pygame.font.SysFont("arial", 21, bold=True)


def draw_text(text, x, y, color=WHITE, use_font=font):
    screen.blit(use_font.render(str(text), True, color), (x, y))

# Generating the valid neighbouring walls which are up, down, left, right
# It also makes sure to exclude the walls in non-existing cells
def neighbours(cell, walls):
    r, c = cell
    for nr, nc in ((r - 1, c), (r, c + 1), (r + 1, c), (r, c - 1)): # Up, down, left, right
        if 0 <= nr < ROWS and 0 <= nc < COLS and (nr, nc) not in walls:
            yield nr, nc

# Reconstructs the path from the end cell back to the starting cell.
# Then it reverses it to show the path in order from the start to the end.
def reconstruct(parent, start, end):
    if end != start and end not in parent:
        return []
    result = [end]
    while result[-1] != start:
        result.append(parent[result[-1]])
    return result[::-1]

# Runs either BFS, DFS or Dijkstra's algorithm depending on the settings.
# BFS uses a queue, DFS uses a stack, Dijkstra's uses a priority queue
def search_events(algorithm, start, end, walls):
    parent = {}
    discovered = {start}
    if algorithm == "DFS":
        frontier = [start]
    elif algorithm == "Dijkstra":
        frontier = [(0, 0, start)]
        counter = 0
        distance = {start: 0}
    else:
        frontier = deque([start])

    while frontier:
        if algorithm == "DFS":
            current = frontier.pop()
        elif algorithm == "Dijkstra":
            cost, _, current = heapq.heappop(frontier)
            if cost != distance[current]:
                continue
        else:
            current = frontier.popleft()

        yield ("visit", current)
        if current == end: # Means we've found the path
            path = reconstruct(parent, start, end)
            for cell in path:
                yield ("path", cell)
            yield ("done", len(path) - 1)
            return

        adjacent = list(neighbours(current, walls))
        if algorithm == "DFS":
            adjacent.reverse()
        for nxt in adjacent:
            if algorithm == "Dijkstra":
                new_cost = cost + 1
                if new_cost < distance.get(nxt, float("inf")):
                    distance[nxt] = new_cost
                    parent[nxt] = current
                    counter += 1
                    heapq.heappush(frontier, (new_cost, counter, nxt))
                    yield ("frontier", nxt)
            elif nxt not in discovered:
                discovered.add(nxt)
                parent[nxt] = current
                frontier.append(nxt)
                yield ("frontier", nxt)

    yield ("done", None)


class Button:
    # Initializes a button
    def __init__(self, label, rect, action):
        self.label = label
        self.rect = pygame.Rect(rect)
        self.action = action

    # Draws the button, highlighting it when it's selected
    def draw(self, active=False):
        color = (14, 116, 144) if active else BUTTON
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        surface = small_font.render(self.label, True, WHITE)
        screen.blit(surface, surface.get_rect(center=self.rect.center))


class App:
    # Initializes the application including settings, starting positions,
    # algorithms, drawing tools, buttons and animation controls.
    def __init__(self):
        self.start = (2, 2)
        self.end = (17, 17)
        self.walls = set()
        self.algorithm = "BFS"
        self.tool = "Wall"
        self.speed = 35
        self.reset_search()
        self.buttons = [
            Button("BFS", (666, 153, 76, 36), "BFS"),
            Button("DFS", (749, 153, 76, 36), "DFS"),
            Button("Dijkstra", (832, 153, 82, 36), "Dijkstra"),
            Button("Wall", (666, 238, 76, 36), "Wall"),
            Button("Start", (749, 238, 76, 36), "Start"),
            Button("End", (832, 238, 82, 36), "End"),
            Button("Run / Pause", (666, 327, 150, 40), "run"),
            Button("Step", (824, 327, 90, 40), "step"),
            Button("Reset Search", (666, 376, 248, 36), "reset"),
            Button("Random Walls", (666, 421, 120, 36), "random"),
            Button("Clear Grid", (794, 421, 120, 36), "clear"),
        ]
        self.slider = pygame.Rect(675, 505, 226, 8)
        self.drag_slider = False
        self.drag_grid = False
        self.erase_drag = False

    # Resets the animation and the statistics while keeping the grid
    def reset_search(self):
        self.visited = set()
        self.frontier = set()
        self.path = set()
        self.events = None
        self.running = False
        self.finished = False
        self.path_length = None
        self.visited_count = 0
        self.elapsed = 0.0
        self.last_tick = 0.0
        self.started_at = None
        self.status = "Choose an algorithm and run"

    # Prepares for new search by resetting results, creating the search generator
    # and recording the simulation start time.
    def prepare(self):
        self.reset_search()
        self.events = search_events(self.algorithm, self.start, self.end, self.walls)
        self.started_at = time.perf_counter()
        self.status = "Searching"

    # Advances the search by processing generated events
    def advance(self):
        if self.finished:
            return
        if self.events is None:
            self.prepare()
        # Process all queue insertions until one meaningful visual step.
        for _ in range(ROWS * COLS * 5):
            try:
                kind, value = next(self.events)
            except StopIteration:
                self.finished = True
                self.running = False
                return
            if kind == "frontier":
                self.frontier.add(value)
            elif kind == "visit":
                self.frontier.discard(value)
                if value not in self.visited:
                    self.visited.add(value)
                    self.visited_count += 1
                break
            elif kind == "path":
                self.path.add(value)
                break
            elif kind == "done":
                self.finished = True
                self.running = False
                self.path_length = value
                self.status = "Path found!" if value is not None else "No path exists"
                break
        self.elapsed = time.perf_counter() - self.started_at

    # Handles the actions selected by the user
    def action(self, name):
        if name in ("BFS", "DFS", "Dijkstra"):
            self.algorithm = name
            self.reset_search()
        elif name in ("Wall", "Start", "End"):
            self.tool = name
        elif name == "run":
            if self.finished:
                self.prepare()
            elif self.events is None:
                self.prepare()
            self.running = not self.running
            if not self.finished:
                self.status = "Searching..." if self.running else "Paused"
        elif name == "step":
            self.running = False
            self.advance()
            if not self.finished:
                self.status = "Paused — step mode"
        elif name == "reset":
            self.reset_search()
        elif name == "clear":
            self.walls.clear()
            self.reset_search()
        elif name == "random":
            self.walls = {
                (r, c) for r in range(ROWS) for c in range(COLS)
                if (r, c) not in (self.start, self.end) and random.random() < 0.27
            }
            self.reset_search()

    # Turning mouse coordinates into a grid cell that is in the GUI
    def grid_cell(self, pos):
        x, y = pos
        if GRID_X <= x < GRID_X + GRID_SIZE and GRID_Y <= y < GRID_Y + GRID_SIZE:
            return ((y - GRID_Y) // CELL, (x - GRID_X) // CELL)
        return None

    # Modifies the grid based on the selected tool and mouse position.
    # Ex. Placing walls, adjusting start/end positions
    def edit_grid(self, pos, erase=False):
        cell = self.grid_cell(pos)
        if cell is None:
            return
        if erase:
            if cell in self.walls:
                self.walls.remove(cell)
                self.reset_search()
        elif self.tool == "Wall":
            if cell not in (self.start, self.end) and cell not in self.walls:
                self.walls.add(cell)
                self.reset_search()
        elif self.tool == "Start" and cell != self.end:
            self.start = cell
            self.walls.discard(cell)
            self.reset_search()
        elif self.tool == "End" and cell != self.start:
            self.end = cell
            self.walls.discard(cell)
            self.reset_search()

    # Slider in bottom right of screen to adjust the speed of the animation
    def set_speed(self, x):
        ratio = max(0, min(1, (x - self.slider.left) / self.slider.width))
        self.speed = int(1 + ratio * 119)

    # Processes keyboard and mouse events such as
    # button clicks, grid editing, keyboard shortcuts etc.
    def handle_event(self, event):
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                self.action("run")
            elif event.key == pygame.K_n:
                self.action("step")
            elif event.key == pygame.K_r:
                self.action("reset")
            elif event.key == pygame.K_c:
                self.action("clear")
            elif event.key == pygame.K_1:
                self.action("BFS")
            elif event.key == pygame.K_2:
                self.action("DFS")
            elif event.key == pygame.K_3:
                self.action("Dijkstra")
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button in (1, 3):
                if event.button == 1 and self.slider.inflate(12, 24).collidepoint(event.pos):
                    self.drag_slider = True
                    self.set_speed(event.pos[0])
                elif event.button == 1:
                    clicked = False
                    for button in self.buttons:
                        if button.rect.collidepoint(event.pos):
                            self.action(button.action)
                            clicked = True
                            break
                    if not clicked and self.grid_cell(event.pos) is not None:
                        self.drag_grid = True
                        self.erase_drag = False
                        self.edit_grid(event.pos)
                elif self.grid_cell(event.pos) is not None:
                    self.drag_grid = True
                    self.erase_drag = True
                    self.edit_grid(event.pos, erase=True)
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button in (1, 3):
                self.drag_grid = False
                self.drag_slider = False
        if event.type == pygame.MOUSEMOTION:
            if self.drag_slider:
                self.set_speed(event.pos[0])
            elif self.drag_grid and (self.erase_drag or self.tool == "Wall"):
                self.edit_grid(event.pos, erase=self.erase_drag)
        return True

    # Renders the complete GUI
    def draw(self):
        screen.fill(BG)
        draw_text("Pathfinder", GRID_X, 24, WHITE, title_font)

        for r in range(ROWS):
            for c in range(COLS):
                cell = (r, c)
                color = EMPTY
                if cell in self.frontier:
                    color = FRONTIER
                if cell in self.visited:
                    color = VISITED
                if cell in self.path:
                    color = PATH
                if cell in self.walls:
                    color = WALL
                if cell == self.start:
                    color = START
                if cell == self.end:
                    color = END
                rect = pygame.Rect(GRID_X + c * CELL, GRID_Y + r * CELL, CELL, CELL)
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, GRID_LINE, rect, 1)
                if cell in (self.start, self.end):
                    letter = "S" if cell == self.start else "E"
                    label = font.render(letter, True, WHITE)
                    screen.blit(label, label.get_rect(center=rect.center))

        pygame.draw.rect(screen, PANEL, (PANEL_X, 76, 280, 600), border_radius=14)
        draw_text("Controls", 666, 96, WHITE, heading_font)
        draw_text("Algorithm", 666, 130, MUTED, small_font)
        draw_text("Drawing tool", 666, 214, MUTED, small_font)
        draw_text("Simulation", 666, 301, MUTED, small_font)
        for button in self.buttons:
            button.draw(button.action in (self.algorithm, self.tool))

        draw_text(f"Animation speed: {self.speed} steps/sec", 666, 476, WHITE, small_font)
        pygame.draw.rect(screen, (71, 85, 105), self.slider, border_radius=4)
        knob_x = self.slider.left + (self.speed - 1) / 119 * self.slider.width
        pygame.draw.circle(screen, ACCENT, (int(knob_x), self.slider.centery), 10)

        draw_text("Statistics", 666, 545, WHITE, heading_font)
        draw_text(f"Visited nodes: {self.visited_count}", 666, 575, WHITE, small_font)
        length = self.path_length if self.path_length is not None else "—"
        draw_text(f"Path length: {length} edges", 666, 598, WHITE, small_font)
        draw_text(f"Time: {self.elapsed:.3f} s", 666, 621, WHITE, small_font)
        draw_text(self.status, 666, 648, ACCENT, small_font)

        draw_text("Green: Start    Red: End    Dark: Wall    Blue: Explored    Yellow: Path", 24, 690, MUTED, small_font)
        draw_text("Left-click: draw/place    Right-click: erase    Space: run/pause    N: step", 24, 710, MUTED, small_font)
        pygame.display.flip()

    # Runs the main application loop continuously, re-drawing the GUI until application is closed
    def run(self):
        active = True
        while active:
            for event in pygame.event.get():
                if not self.handle_event(event):
                    active = False
            now = time.perf_counter()
            if self.running and now - self.last_tick >= 1.0 / self.speed:
                self.advance()
                self.last_tick = now
            self.draw()
            clock.tick(FPS)
        pygame.quit()


if __name__ == "__main__":
    App().run()
