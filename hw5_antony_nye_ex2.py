"""
Homework 5, Exercise 2
Anthony Nye
December 8, 2026
"""

import threading
import time

compleated_orders = 0 

lock = threading.Lock() #Capital L, damn "bug" messing me up for 30 minutes

def process_order(name, delay):

    global compleated_orders

    print(f"{name} started")

    time.sleep(delay)

    print(f"{name} completed")

    with lock:
        temp = compleated_orders
        compleated_orders = temp + 1

def main():

    orders = [
        ("Order A", 3),
        ("Order B", 5),
        ("Order C", 2),
        ("Order D", 4),
    ]

    threads = [
        threading.Thread(target=process_order, args=(name, delay))
        for name, delay in orders
    ]

    start_time = time.perf_counter()

    for t in threads:
        t.start()

    for t in threads:
        t.join()

    Elapsed_time = time.perf_counter() - start_time

    print(f"Completed Orders: {compleated_orders}")
    print(f"Total Time: {Elapsed_time:.2f}")

if __name__ == "__main__":
    main()