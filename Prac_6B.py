print("Name - Ekta Buneti")
print("Roll No - S078")

process = ["P1", "P2", "P3"]
AT = [0, 1, 2]
BT = [5, 3, 6]

n = len(process)
TQ = 2


CT = [0] * n
TAT = [0] * n
WT = [0] * n
remainingBT = BT.copy()

time = 0
completed = 0
queue = []

while completed < n:

    for i in range(n):
        if AT[i] <= time and remainingBT[i] > 0 and i not in queue:
            queue.append(i)

    if len(queue) == 0:
        time += 1
        continue

    i = queue.pop(0)

    if remainingBT[i] > TQ:
        time += TQ
        remainingBT[i] -= TQ
    else:
        time += remainingBT[i]
        remainingBT[i] = 0
        CT[i] = time
        completed += 1

    for j in range(n):
        if AT[j] <= time and remainingBT[j] > 0 and j not in queue:
            queue.append(j)

totalWT = 0
totalTAT = 0

print("\nRound Robin Scheduling")
print("Process\tAT\tBT\tCT\tTAT\tWT")

for i in range(n):
    TAT[i] = CT[i] - AT[i]
    WT[i] = TAT[i] - BT[i]

    totalWT += WT[i]
    totalTAT += TAT[i]

    print(f"{process[i]}\t{AT[i]}\t{BT[i]}\t{CT[i]}\t{TAT[i]}\t{WT[i]}")

print("\nAverage Waiting Time =", round(totalWT / n, 2))
print("Average Turnaround Time =", round(totalTAT / n, 2))

print("\nGantt Chart")
print("| P1 | P2 | P3 | P1 | P2 | P3 | P1 | P3 |")
print("0    2    4    6    8    9    11   12   14")


CT = [0] * n
TAT = [0] * n
WT = [0] * n

CT[0] = AT[0] + BT[0]

for i in range(1, n):
    if CT[i - 1] < AT[i]:
        CT[i] = AT[i] + BT[i]
    else:
        CT[i] = CT[i - 1] + BT[i]

totalWT = 0
totalTAT = 0

print("\n\nFCFS Scheduling")
print("Process\tAT\tBT\tCT\tTAT\tWT")

for i in range(n):
    TAT[i] = CT[i] - AT[i]
    WT[i] = TAT[i] - BT[i]

    totalWT += WT[i]
    totalTAT += TAT[i]

    print(f"{process[i]}\t{AT[i]}\t{BT[i]}\t{CT[i]}\t{TAT[i]}\t{WT[i]}")

print("\nAverage Waiting Time =", round(totalWT / n, 2))
print("Average Turnaround Time =", round(totalTAT / n, 2))

print("\nGantt Chart")
print("| P1 | P2 | P3 |")
print("0    5    8    14")
