f = open("input.txt")
raw_buttons = [line.strip() for line in f if line.strip()]
f.close()


buttons = []
for item in raw_buttons:
    if item.startswith("[") and "] [" in item:
        for part in item.split("] ["):
            buttons.append(part.strip("[]"))
    else:
        buttons.append(item.strip("[]"))


def press_button(val: int, label: str) -> int:
    if label == "oct":
        return int(oct(val)[2:])
    if label == "bksp":
        s = str(val)
        return 0 if len(s) <= 1 else int(s[:-1])
    if "->" in label:
        old, new = label.split("->", 1)
        replaced = str(val).replace(old, new)
        return int(replaced) if replaced else 0
    if label.startswith("*"):
        return val * int(label[1:])
    if label.startswith("/"):
        return val // int(label[1:])
    if val == 0:
        return int(label)
    return int(str(val) + label)


reachable = {0}
frontier = {0}

for _ in range(3):
    next_frontier = set()
    for val in frontier:
        for btn in buttons:
            nxt = press_button(val, btn)
            if nxt not in reachable:
                reachable.add(nxt)
                next_frontier.add(nxt)
    frontier = next_frontier

print(sum(reachable))