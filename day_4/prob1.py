f = open("input.txt")
lines = [line.strip() for line in f if line.strip()]
f.close()


def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for k in range(1, n + 1):
        valid = True
        for rem in range(k):
            seen_color = None
            for idx in range(rem, n, k):
                ch = barcode[idx]
                if ch != "?":
                    if seen_color is None:
                        seen_color = ch
                    elif seen_color != ch:
                        valid = False
                        break
            if not valid:
                break
        if valid:
            return k
    return n


total = sum(min_instructions(line) for line in lines)
print(total)