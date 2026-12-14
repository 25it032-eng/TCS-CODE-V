
from collections import deque

def solve():
    m, n = map(int, input().split())
    grid = [input().strip().replace(" ", "") for _ in range(m)]

    src = []
    dest = []

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 'l':
                src.append((i, j))
            elif grid[i][j] == 'L':
                dest.append((i, j))

    length = len(src)

    def get_state(cells):
        cells.sort()
        if cells[0][0] == cells[-1][0]:
            return (cells[0][0], cells[0][1], 0)
        return (cells[0][0], cells[0][1], 1)

    start = get_state(src)
    target = get_state(dest)

    def valid(r, c, d):
        if d == 0:  # Horizontal
            if c + length > n:
                return False
            return all(grid[r][j] != 'B'
                       for j in range(c, c + length))
        else:  # Vertical
            if r + length > m:
                return False
            return all(grid[i][c] != 'B'
                       for i in range(r, r + length))

    def can_rotate(r, c):
        if r + length > m or c + length > n:
            return False

        for i in range(r, r + length):
            for j in range(c, c + length):
                if grid[i][j] == 'B':
                    return False
        return True

    q = deque([(start[0], start[1], start[2], 0)])
    visited = {start}

    while q:
        r, c, d, steps = q.popleft()

        if (r, c, d) == target:
            print(steps)
            return

        # Move in four directions
        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nr, nc = r + dr, c + dc

            if valid(nr, nc, d):
                state = (nr, nc, d)

                if state not in visited:
                    visited.add(state)
                    q.append((nr, nc, d, steps + 1))

        # Rotate the ladder
        if can_rotate(r, c):
            nd = 1 - d
            state = (r, c, nd)

            if state not in visited:
                visited.add(state)
                q.append((r, c, nd, steps + 1))

    print("Impossible")


solve()
