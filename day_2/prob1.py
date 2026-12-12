PATTERN = "roygbv"
CYCLE = len(PATTERN)
INDEX = {ch: i for i, ch in enumerate(PATTERN)}



STEPS = [[((target - cur - 1) % CYCLE) + 1 for target in range(CYCLE)] for cur in range(CYCLE)]

with open("input.txt") as f:
    program = f.read().strip()

pos = 0
total = 0

for ch in program:
    if ch in INDEX:
        step = STEPS[pos][INDEX[ch]]
        total += step
        pos = (pos + step) % CYCLE

print(total)