#Practical 7
'''Aim - Aim: Process Synchronization and Bounded Buffer Problem
Simulate producer-consumer bounded buffer using mutex and semaphores.
Implement buffer control with synchronized access.
Introduce circular queue techniques for managing shared buffers.    '''

print("Name - Ekta Buneti")
print("ROll NO - S078")
import threading
import time

BUFFER_SIZE = 5

buffer = [None] * BUFFER_SIZE
in_index = 0
out_index = 0

# Semaphores
empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)

# Mutex
mutex = threading.Lock()


def producer():
    global in_index

    for item in range(1, 11):
        empty.acquire()          # Wait for empty space

        with mutex:              # Critical section
            buffer[in_index] = item
            print("Produced:", item, "at position", in_index)
            in_index = (in_index + 1) % BUFFER_SIZE

        full.release()           # Increase filled slots
        time.sleep(1)


def consumer():
    global out_index

    for i in range(1, 11):
        full.acquire()            # Wait for an available item

        with mutex:              # Critical section
            item = buffer[out_index]
            buffer[out_index] = None
            print("Consumed:", item, "from position", out_index)
            out_index = (out_index + 1) % BUFFER_SIZE

        empty.release()           # Increase empty slots
        time.sleep(1)


# Create threads
producer_thread = threading.Thread(target=producer)
consumer_thread = threading.Thread(target=consumer)

# Start threads
producer_thread.start()
consumer_thread.start()

# Wait for threads to finish
producer_thread.join()
consumer_thread.join()

print("\nProducer-Consumer execution completed.")
