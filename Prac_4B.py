print("Name - Ekta Buneti")
print("Roll No - S078")
process = ["P1", "P2", "P3", "P4"]
AT = [0, 2, 4, 5]
BT = [7, 4, 1, 4]

n = len(process)

completed = [False] * n
CT = [0] * n
TAT = [0] * n
WT = [0] * n

current_time = 0
completed_count = 0

while completed_count < n:

    idx = -1
    min_bt = 9999

    for i in range(n):
        if not completed[i] and AT[i] <= current_time:
            if BT[i] < min_bt:
                min_bt = BT[i]
                idx = i

    if idx == -1:
        current_time += 1
        continue

    current_time += BT[idx]
    CT[idx] = current_time
    completed[idx] = True
    completed_count += 1

totalWT = 0
totalTAT = 0

print("Process\tAT\tBT\tCT\tTAT\tWT")

for i in range(n):
    TAT[i] = CT[i] - AT[i]
    WT[i] = TAT[i] - BT[i]

    totalWT += WT[i]
    totalTAT += TAT[i]

    print(f"{process[i]}\t{AT[i]}\t{BT[i]}\t{CT[i]}\t{TAT[i]}\t{WT[i]}")

print("\nAverage Waiting Time =", totalWT / n)
print("Average Turnaround Time =", totalTAT / n)

print("\nGantt Chart")
print("| P1 | P3 | P2 | P4 |")
print("0 7 8 12 16")
