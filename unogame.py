
def solve():
    n = int(input())

    names = input().split()
    skills = list(map(int, input().split()))

    index = {name: i for i, name in enumerate(names)}

    friends = []
    f = int(input())

    for _ in range(f):
        a, b = input().split()
        friends.append((index[a], index[b]))

    rivals = []
    r = int(input())

    for _ in range(r):
        a, b = input().split()
        rivals.append((index[a], index[b]))

    limit = int(input())

    friend = [-1] * n

    for a, b in friends:
        friend[a] = b
        friend[b] = a

    rival_masks = [0] * n

    for a, b in rivals:
        rival_masks[a] |= (1 << b)
        rival_masks[b] |= (1 << a)

    best = 0

    def dfs(i, mask, score, count):
        nonlocal best

        if score > limit:
            return

        if i == n:
            best = max(best, count)
            return

        # Pruning: even selecting everyone remaining
        # cannot improve the current answer.
        if count + (n - i) <= best:
            return

        # Option 1: Skip current player.
        # If their friend was already selected,
        # skipping is not allowed.
        if friend[i] == -1 or not (mask & (1 << friend[i])):
            dfs(i + 1, mask, score, count)

        # Option 2: Select current player.
        # If they have a friend, select both together.
        if friend[i] != -1:
            j = friend[i]

            if j < i:
                return

            cost = skills[i] + skills[j]
            new_mask = (1 << i) | (1 << j)

            if mask & new_mask:
                return

            if (rival_masks[i] & mask) or (rival_masks[j] & mask):
                return

            if rival_masks[i] & (1 << j):
                return

            if score + cost <= limit:
                dfs(i + 1, mask | new_mask,
                    score + cost, count + 2)

        else:
            if not (rival_masks[i] & mask):
                if score + skills[i] <= limit:
                    dfs(i + 1, mask | (1 << i),
                        score + skills[i], count + 1)

    dfs(0, 0, 0, 0)

    print(best)


solve()
