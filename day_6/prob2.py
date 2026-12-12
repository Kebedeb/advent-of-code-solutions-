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


def reconstruct_grid():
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

        return grid if len(pos) == m * m else None

    return try_layout((0, 1), (1, 0)) or try_layout((1, 0), (0, 1))


def symmetries(g):
    size = len(g)

    def rot90(arr):
        return [[arr[size - 1 - c][r] for c in range(size)] for r in range(size)]

    def flip_h(arr):
        return [list(reversed(row)) for row in arr]

    out = []
    for base in (g, flip_h(g)):
        cur = base
        for _ in range(4):
            out.append(cur)
            cur = rot90(cur)
    return out


anchors = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
target_id = 2026

base_grid = reconstruct_grid()
answer = None

for g in symmetries(base_grid):
    lpos = {g[r][c]: (r, c) for r in range(m) for c in range(m)}
    if not all(aid in lpos for aid in anchors):
        continue

    anchor_list = list(anchors.items())
    sx_set = set()
    sy_set = set()
    for i in range(len(anchor_list)):
        id_a, (xa, ya) = anchor_list[i]
        ra, ca = lpos[id_a]
        for j in range(i + 1, len(anchor_list)):
            id_b, (xb, yb) = anchor_list[j]
            rb, cb = lpos[id_b]
            if rb != ra and (xb - xa) % (rb - ra) == 0:
                sx_set.add((xb - xa) // (rb - ra))
            if cb != ca and (yb - ya) % (cb - ca) == 0:
                sy_set.add((yb - ya) // (cb - ca))

    for sx in sx_set:
        for sy in sy_set:
            id0, (x0, y0) = anchor_list[0]
            r0, c0 = lpos[id0]
            ox = x0 - sx * r0
            oy = y0 - sy * c0
            if all(
                (ox + sx * lpos[aid][0], oy + sy * lpos[aid][1]) == coords
                for aid, coords in anchors.items()
            ):
                tr, tc = lpos[target_id]
                answer = (ox + sx * tr, oy + sy * tc)
                break
        if answer is not None:
            break
    if answer is not None:
        break

print(f"{answer[0]},{answer[1]}")