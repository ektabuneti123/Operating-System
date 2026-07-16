from multiprocessing import Process, Queue
import time
import random
print("Name - Ekta Buneti")
print("Roll no - F077")

def producer(q):
    for i in range(6):
        item = random.randint(1, 100)
        print("Produced:", item)
        q.put(item)      # Waits if queue is full
        time.sleep(1)

def consumer(q):
    for i in range(6):
        item = q.get()   # Waits if queue is empty
        print("Consumed:", item)
        time.sleep(2)

if __name__ == "__main__":
    q = Queue(maxsize=3)   # Queue size limit = 3

    p1 = Process(target=producer, args=(q,))
    p2 = Process(target=consumer, args=(q,))

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print("Done")
