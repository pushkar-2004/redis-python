import threading
import time

def task(n):
    for i in range(3):
        print(f"Thread {n}: {i}")
        time.sleep(1)

threads = []

for i in range(3):
    t = threading.Thread(target=task, args=(i,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()