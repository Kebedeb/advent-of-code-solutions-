PATTERN = "roygbv"
CYCLE = len(PATTERN)
INDEX = {ch: i for i, ch in enumerate(PATTERN)}


STEPS = [
    [((target - cur - 1) % CYCLE) + 1 for target in range(CYCLE)]
    for cur in range(CYCLE)
]

f = open("input.txt")
program = f.read().strip()
f.close()

counts = {ch: 0 for ch in PATTERN}
for ch in program:
    if ch in counts:
        counts[ch] += 1

pos = 0
total = 0
total_steps = sum(counts.values())

for _ in range(total_steps):
    best_ch = None
    best_step = -1

    for ch in PATTERN:
        if counts[ch] > 0:
            step = STEPS[pos][INDEX[ch]]
            if step > best_step:
                best_step = step
                best_ch = ch

    counts[best_ch] -= 1
    total += best_step
    pos = (pos + best_step) % CYCLE

print(total)