from collections import deque

f = open("input.txt")
lines = [line.strip() for line in f if line.strip()]
f.close()

adj = {}
for line in lines:
    left, right = line.split("-", 1)
    u = int(left.strip())
    adj.setdefault(u, set())
    if right.strip():
        for token in right.split(","):
            v = int(token.strip())
            adj.setdefault(v, set())
            adj[u].add(v)
            adj[v].add(u)

nodes = list(adj.keys())
n = len(nodes)
m = int(round(n ** 0.5))

corners = [u for u, nbrs in adj.items() if len(nbrs) == 2]
start = corners[0]
n1, n2 = sorted(adj[start])


def try_layout(p1, p2):
    grid = [[None] * m for _ in range(m)]
    pos = {start: (0, 0), n1: p1, n2: p2}
    grid[0][0] = start
    grid[p1[0]][p1[1]] = n1
    grid[p2[0]][p2[1]] = n2

    q = deque([start, n1, n2])
    while q:
        u = q.popleft()
        ur, uc = pos[u]
        adj_slots = [
            (ur + dr, uc + dc)
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1))
            if 0 <= ur + dr < m and 0 <= uc + dc < m
        ]
        placed_nbrs = [v for v in adj[u] if v in pos]
        taken = {pos[v] for v in placed_nbrs}
        unplaced_nbrs = [v for v in adj[u] if v not in pos]
        free_slots = [s for s in adj_slots if s not in taken and grid[s[0]][s[1]] is None]

        if len(unplaced_nbrs) > len(free_slots):
            return None

        used_slots = set()
        for v in unplaced_nbrs:
            v_placed = [w for w in adj[v] if w in pos]
            matches = [
                (sr, sc)
                for sr, sc in free_slots
                if (sr, sc) not in used_slots
                and all(abs(pos[w][0] - sr) + abs(pos[w][1] - sc) == 1 for w in v_placed)
            ]
            if not matches:
                return None
            sr, sc = matches[0]
            used_slots.add((sr, sc))
            grid[sr][sc] = v
            pos[v] = (sr, sc)
            q.append(v)

    if len(pos) != m * m:
        return None
    return grid


solved_grid = try_layout((0, 1), (1, 0)) or try_layout((1, 0), (0, 1))
print(solved_grid[m // 2][m // 2])