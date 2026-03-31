class Cell:
    def __init__(self, row, col):
        self.row = row
        self.col = col

        self.is_start = False
        self.is_end = False
        self.is_barrier = False
        self.is_path = False


def make_grid(rows, cols):
    grid = []

    for r in range(rows):
        current_row = []

        for c in range(cols):
            current_row.append(Cell(r, c))

        grid.append(current_row)

    return grid