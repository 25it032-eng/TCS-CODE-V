
import heapq

def solve():
    n, m = map(int, input().split())

    grid = [list(map(int, input().split())) for _ in range(n)]

    sr, sc = map(int, input().split())
    dr, dc = map(int, input().split())

    sr -= 1
    sc -= 1
    dr -= 1
    dc -= 1

    k = int(input())

    blocked = set()
    for _ in range(k):
        r, c = map(int, input().split())
        blocked.add((r - 1, c - 1))

    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    INF = float('inf')

    dist = [[INF] * m for _ in range(n)]
    dist[sr][sc] = 0

    pq = [(0, sr, sc)]

    while pq:
        cost, r, c = heapq.heappop(pq)

        if cost != dist[r][c]:
            continue

        if (r, c) == (dr, dc):
            print(cost)
            return

        neighbors = []

        for dx, dy in directions:
            nr = r + dx
            nc = c + dy

            if (0 <= nr < n and
                0 <= nc < m and
                (nr, nc) not in blocked):

                neighbors.append((nr, nc))

        current_value = grid[r][c]

        max_neighbor = max(
            (grid[x][y] for x, y in neighbors),
            default=-INF
        )

        current_is_max = current_value >= max_neighbor

        for nr, nc in neighbors:

            # Find the maximum value among all
            # neighbours except the selected cell.
            other_max = max(
                (grid[x][y] for x, y in neighbors
                 if (x, y) != (nr, nc)),
                default=-INF
            )

            threshold = other_max

            # Special condition:
            # If current cell is already maximum,
            # selected neighbour must exceed it.
            if current_is_max:
                threshold = max(threshold, current_value)

            # Minimum addition to make selected
            # neighbour the unique maximum.
            extra = max(
                0,
                threshold - grid[nr][nc] + 1
            )

            new_cost = cost + extra

            if new_cost < dist[nr][nc]:
                dist[nr][nc] = new_cost
                heapq.heappush(
                    pq, (new_cost, nr, nc)
                )

    print(-1)


solve()
