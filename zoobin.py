
from collections import deque, defaultdict

def solve():
    E = int(input())

    start_edges = []
    for _ in range(E):
        a, b = map(int, input().split())
        start_edges.append((min(a, b), max(a, b)))

    target_edges = []
    for _ in range(E):
        a, b = map(int, input().split())
        target_edges.append((min(a, b), max(a, b)))

    start = tuple(sorted(start_edges))
    target = tuple(sorted(target_edges))

    if start == target:
        print(0)
        return

    def get_cycles(state):
        adj = defaultdict(list)
        vertices = set()

        for a, b in state:
            adj[a].append(b)
            adj[b].append(a)
            vertices.add(a)
            vertices.add(b)

        cycles = set()

        def dfs(start, curr, path, visited):
            for nxt in adj[curr]:

                if nxt == start and len(path) >= 3:
                    cycle = tuple(path)

                    rev = cycle[::-1]

                    def normalize(c):
                        rotations = [
                            c[i:] + c[:i]
                            for i in range(len(c))
                        ]
                        return min(rotations)

                    cycles.add(
                        min(normalize(cycle), normalize(rev))
                    )

                elif nxt > start and nxt not in visited:
                    dfs(
                        start,
                        nxt,
                        path + [nxt],
                        visited | {nxt}
                    )

        for v in vertices:
            dfs(v, v, [v], {v})

        return cycles

    def rotate(state, cycle, direction):
        k = len(cycle)
        mapping = {}

        for i in range(k):
            mapping[cycle[i]] = cycle[(i + direction) % k]

        new_edges = []

        for a, b in state:
            x = mapping.get(a, a)
            y = mapping.get(b, b)

            new_edges.append((min(x, y), max(x, y)))

        return tuple(sorted(new_edges))

    q = deque([(start, 0)])
    visited = {start}

    while q:
        state, steps = q.popleft()

        if state == target:
            print(steps)
            return

        cycles = get_cycles(state)

        for cycle in cycles:
            for direction in (1, -1):

                new_state = rotate(state, cycle, direction)

                if new_state not in visited:
                    if new_state == target:
                        print(steps + 1)
                        return

                    visited.add(new_state)
                    q.append((new_state, steps + 1))

    print(-1)


solve()
