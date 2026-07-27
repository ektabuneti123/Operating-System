print("Name - Ekta Buneti")
print("Roll No - S078")
process = ["P1", "P2", "P3", "P4"]
AT = [0, 1, 2, 3]
BT = [5, 3, 8, 6]

n = len(process)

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
print("| P1 | P2 | P3 | P4 |")
print("0 5 8 16 22")
