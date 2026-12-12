MAX_VALUE = 9999

f = open("input.txt", encoding="utf-8")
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
        nxt = int(oct(val)[2:])
    elif label == "bksp":
        s = str(val)
        nxt = 0 if len(s) <= 1 else int(s[:-1])
    elif "->" in label:
        old, new = label.split("->", 1)
        replaced = str(val).replace(old, new)
        nxt = int(replaced) if replaced else 0
    elif label.startswith("*"):
        nxt = val * int(label[1:])
    elif label.startswith("/"):
        nxt = val // int(label[1:])
    else:
        if val == 0:
            nxt = int(label)
        else:
            nxt = int(str(val) + label)

    if nxt > MAX_VALUE:
        return val
    return nxt


visited = {0}
frontier = [0]

while frontier:
    next_frontier = []
    for val in frontier:
        for btn in buttons:
            nxt = press_button(val, btn)
            if nxt not in visited:
                visited.add(nxt)
                next_frontier.append(nxt)
    frontier = next_frontier

print(sum(visited))