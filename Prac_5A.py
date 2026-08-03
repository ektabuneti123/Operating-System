import threading
print("Name - Ekta buneti")
print("Roll No - S078")
# Function to calculate factorial
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

# Function to run in each thread
def task(n):
    result = factorial(n)
    print(f"Factorial of {n} = {result}")

# Main program
if __name__ == "__main__":
    print("Multi-threaded Factorial Calculator\n")

    numbers = [3, 5, 7]

    threads = []

    # Create and start threads
    for num in numbers:
        t = threading.Thread(target=task, args=(num,))
        threads.append(t)
        t.start()

    # Wait for all threads to finish
    for t in threads:
        t.join()

    print("\nAll threads completed.")
