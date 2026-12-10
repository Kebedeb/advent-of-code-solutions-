f = open("input.txt")
lines = [line.strip() for line in f if line.strip()]
f.close()

trees = set()
for r, row in enumerate(lines):
    for c, ch in enumerate(row):
        if ch == "#":
            trees.add((r, c))

squares = 0
for r1, c1 in trees:
    for r2, c2 in trees:
        if r2 == r1 and c2 > c1:
            d = c2 - c1
            if (r1 + d, c1) in trees and (r1 + d, c2) in trees:
                squares += 1

print(squares)