f = open("input.txt")
grid = [line.rstrip("\r\n") for line in f if line.strip()]
f.close()

trees = set()
tree_list = []

for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "#":
            pt = (r, c)
            trees.add(pt)
            tree_list.append(pt)

found_squares = set()
n = len(tree_list)

for i in range(n):
    r1, c1 = tree_list[i]
    for j in range(n):
        if i == j:
            continue
        r2, c2 = tree_list[j]
        dr = r2 - r1
        dc = c2 - c1

        
        p3a = (r2 - dc, c2 + dr)
        p4a = (r1 - dc, c1 + dr)
        if p3a in trees and p4a in trees:
            found_squares.add(frozenset(((r1, c1), (r2, c2), p3a, p4a)))

        
        p3b = (r2 + dc, c2 - dr)
        p4b = (r1 + dc, c1 - dr)
        if p3b in trees and p4b in trees:
            found_squares.add(frozenset(((r1, c1), (r2, c2), p3b, p4b)))

print(len(found_squares))