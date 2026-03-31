from collections import deque


def get_neighbors(grid, cell):
    rows = len(grid)
    cols = len(grid[0])

    directions = [
        (-1, 0),   
        (1, 0),    
        (0, -1),   
        (0, 1)     
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = cell.row + dr
        new_col = cell.col + dc

        if 0 <= new_row < rows and 0 <= new_col < cols:
            neighbors.append(grid[new_row][new_col])

    return neighbors


def bfs(grid, start, end):
    queue = deque([start])

    visited = set()
    visited.add((start.row, start.col))

    previous = {}

    while queue:
        current = queue.popleft()

        if current == end:
            break

        neighbors = get_neighbors(grid, current)

        for neighbor in neighbors:
            key = (neighbor.row, neighbor.col)

            if key not in visited and not neighbor.is_barrier:
                visited.add(key)
                queue.append(neighbor)
                previous[neighbor] = current

    path = []
    current = end

    while current in previous:
        path.append(current)
        current = previous[current]

    path.append(start)
    path.reverse()

    return path