# 13.Write a Python program using threading.Lock to safely increment a shared counter across multiple threads.

import threading

# Shared resource
counter = 0

# Create a Lock object
lock = threading.Lock()

def increment_counter(num_increments):
    global counter
    for _ in range(num_increments):
        
        with lock:
            counter += 1
threads = []
num_threads = 5
increments_per_thread = 100000

for _ in range(num_threads):
    t = threading.Thread(target=increment_counter, args=(increments_per_thread))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print(f"Expected Counter Value: {num_threads * increments_per_thread}")
print(f"Actual Counter Value:   {counter}")
