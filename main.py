import pygame
from grid import make_grid
from bfs import bfs

ROWS, COLS = 20, 20
CELL_SIZE = 25
MARGIN = 1
WIDTH = COLS * (CELL_SIZE + MARGIN)
HEIGHT = ROWS * (CELL_SIZE + MARGIN)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pathfinding Visualizer")

grid = make_grid(ROWS, COLS)

start = grid[0][0]
start.is_start = True

end = grid[ROWS - 1][COLS - 1]
end.is_end = True

for r in range(5, 15):
    grid[r][10].is_barrier = True


def draw():
    screen.fill((255, 255, 255))

    for row in grid:
        for cell in row:
            color = (255, 255, 255)

            if cell.is_barrier:
                color = (0, 0, 0)
            elif cell.is_start:
                color = (0, 255, 0)
            elif cell.is_end:
                color = (255, 0, 0)
            elif cell.is_path:
                color = (0, 0, 255)

            pygame.draw.rect(
                screen,
                color,
                (
                    cell.col * (CELL_SIZE + MARGIN),
                    cell.row * (CELL_SIZE + MARGIN),
                    CELL_SIZE,
                    CELL_SIZE,
                ),
            )

    pygame.display.update()


path = bfs(grid, start, end)

for cell in path:
    if not cell.is_start and not cell.is_end:
        cell.is_path = True


running = True
while running:
    draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

pygame.quit()