import threading
import time

print("Name - Ekta Buneti")
print("Roll No - S078")

# Function for each task
def task(name):
    print(f"{name} started")
    time.sleep(2)  # Simulate work
    print(f"{name} finished")

# ---------------- Sequential Execution ----------------
print("\n--- Sequential Execution ---")
start_time = time.time()

task("Task 1")
task("Task 2")
task("Task 3")
task("Task 4")

end_time = time.time()

print("Sequential Execution Time:", round(end_time - start_time, 2), "seconds")

# ---------------- Threaded Execution ----------------
print("\n--- Threaded Execution ---")
start_time = time.time()

# Create threads
t1 = threading.Thread(target=task, args=("Task 1",))
t2 = threading.Thread(target=task, args=("Task 2",))
t3 = threading.Thread(target=task, args=("Task 3",))
t4 = threading.Thread(target=task, args=("Task 4",))

# Start threads
t1.start()
t2.start()
t3.start()
t4.start()

# Wait for all threads to finish
t1.join()
t2.join()
t3.join()
t4.join()

end_time = time.time()

print("Threaded Execution Time:", round(end_time - start_time, 2), "seconds")

# Comparison
print("\n--- Comparison ---")
print("Sequential execution takes about 8 seconds because each task runs one after another.")
print("Threaded execution takes about 2 seconds because all four tasks run simultaneously.")
print("Threading is more efficient for I/O-bound tasks (like time.sleep()) because it allows multiple tasks to wait at the same time.")
