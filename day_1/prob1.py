file = open("input.txt", "r")

counts = {}

for line in file:
    num = int(line.strip())
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

file.close()

sorted_nums = sorted(counts.items(), key=lambda x: x[1], reverse=True)


top1 = sorted_nums[0][0]
top2 = sorted_nums[1][0]
top3 = sorted_nums[2][0]

answer = top1 * top2 * top3
print(answer)