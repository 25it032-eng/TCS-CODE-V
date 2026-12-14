def is_horizontal_rod(r, grid, n, m):
    has_rod = False

    for c in range(m):
        ch = grid[r][c]

        if ch == '.':
            return False

        if ch == 'R':
            has_rod = True
        else:
            if r == 0 or r == n - 1:
                return False

            if grid[r - 1][c] != 'C' or grid[r + 1][c] != 'C':
                return False

    return has_rod


def is_vertical_rod(c, grid, n, m):
    has_rod = False

    for r in range(n):
        ch = grid[r][c]

        if ch == '.':
            return False

        if ch == 'R':
            has_rod = True
        else:
            if c == 0 or c == m - 1:
                return False

            if grid[r][c - 1] != 'C' or grid[r][c + 1] != 'C':
                return False

    return has_rod


def main():
    n, m = map(int, input().split())

    grid = []
    for _ in range(n):
        grid.append(list(input().replace(" ", "")))

    horizontal = True
    rod_line = -1

    # Find horizontal rod
    for r in range(n):
        if is_horizontal_rod(r, grid, n, m):
            rod_line = r
            horizontal = True
            break

    # Find vertical rod if horizontal not found
    if rod_line == -1:
        for c in range(m):
            if is_vertical_rod(c, grid, n, m):
                rod_line = c
                horizontal = False
                break

    if rod_line == -1:
        print(0)
        return

    def on_rod_line(r, c):
        return r == rod_line if horizontal else c == rod_line

    def inside(r, c):
        return 0 <= r < n and 0 <= c < m

    def passable(r, c):
        if not inside(r, c):
            return False

        if grid[r][c] == 'C':
            return True

        if grid[r][c] != 'R':
            return False

        if horizontal:
            return (
                inside(r - 1, c) and inside(r + 1, c)
                and grid[r - 1][c] == 'C'
                and grid[r + 1][c] == 'C'
            )
        else:
            return (
                inside(r, c - 1) and inside(r, c + 1)
                and grid[r][c - 1] == 'C'
                and grid[r][c + 1] == 'C'
            )

    # Find cable starting point
    start_r = -1
    start_c = -1

    for r in range(n):
        for c in range(m):
            boundary = (r == 0 or r == n - 1 or c == 0 or c == m - 1)

            if not boundary or grid[r][c] != 'C' or on_rod_line(r, c):
                continue

            neighbours = 0

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                if passable(r + dr, c + dc):
                    neighbours += 1

            if neighbours == 1:
                start_r, start_c = r, c
                break

        if start_r != -1:
            break

    if start_r == -1:
        print(0)
        return

    visited = [[False] * m for _ in range(n)]

    prev_r, prev_c = -1, -1
    curr_r, curr_c = start_r, start_c

    winding = 0

    dr = [1, -1, 0, 0]
    dc = [0, 0, 1, -1]

    # Trace the cable
    while True:
        visited[curr_r][curr_c] = True

        next_r, next_c = -1, -1

        if on_rod_line(curr_r, curr_c):
            direction = (
                curr_r - prev_r if horizontal
                else curr_c - prev_c
            )

            winding += (1 if grid[curr_r][curr_c] == 'C' else -1) * direction

            tr = curr_r + (curr_r - prev_r)
            tc = curr_c + (curr_c - prev_c)

            if passable(tr, tc):
                next_r, next_c = tr, tc

        else:
            for d in range(4):
                tr = curr_r + dr[d]
                tc = curr_c + dc[d]

                if passable(tr, tc) and not visited[tr][tc]:
                    next_r, next_c = tr, tc
                    break

        if next_r == -1:
            break

        prev_r, prev_c = curr_r, curr_c
        curr_r, curr_c = next_r, next_c

    print(abs(winding) // 2)


if __name__ == "__main__":
    main()