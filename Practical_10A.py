print("Name - Ekta Buneti");
print("Roll No - S078");


def fcfs(requests, head):
    sequence = [head] + requests
    movement = sum(abs(sequence[i] - sequence[i-1])
                   for i in range(1, len(sequence)))
    return movement


def sstf(requests, head):
    requests = requests.copy()
    movement = 0
    current = head

    while requests:
        nearest = min(requests, key=lambda x: abs(x - current))
        movement += abs(nearest - current)
        current = nearest
        requests.remove(nearest)

    return movement


def cscan(requests, head, disk_size):
    requests = sorted(requests)
    right = [x for x in requests if x >= head]
    left = [x for x in requests if x < head]

    movement = 0
    current = head

    for x in right:
        movement += abs(x - current)
        current = x

    if left:
        movement += abs((disk_size - 1) - current)
        current = disk_size - 1
        movement += disk_size - 1
        current = 0

        for x in left:
            movement += abs(x - current)
            current = x

    return movement


def clook(requests, head):
    requests = sorted(requests)
    right = [x for x in requests if x >= head]
    left = [x for x in requests if x < head]

    movement = 0
    current = head

    for x in right:
        movement += abs(x - current)
        current = x

    if left:
        movement += abs(current - left[0])
        current = left[0]

        for x in left[1:]:
            movement += abs(x - current)
            current = x

    return movement


def rss(requests, head):
    
    movement = 0
    current = head

    for x in requests:
        movement += abs(x - current)
        current = x

    return movement



requests = list(map(int, input("Enter disk requests: ").split()))
head = int(input("Enter initial head position: "))
disk_size = int(input("Enter disk size: "))

print("\nDisk Head Movement")
print("FCFS   :", fcfs(requests, head))
print("SSTF   :", sstf(requests, head))
print("C-SCAN :", cscan(requests, head, disk_size))
print("C-LOOK :", clook(requests, head))
print("RSS    :", rss(requests, head))
