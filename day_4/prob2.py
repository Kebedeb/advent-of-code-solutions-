f = open("input.txt")
barcode = "".join(line.strip() for line in f if line.strip())
f.close()


def min_instructions(seq: str) -> int:
    n = len(seq)
    for k in range(1, n + 1):
        valid = True
        for rem in range(k):
            seen_color = None
            for idx in range(rem, n, k):
                ch = seq[idx]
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


print(min_instructions(barcode))