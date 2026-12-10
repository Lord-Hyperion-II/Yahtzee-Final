"""
Homework 5, Exercise 1
Anthony Nye
December 8, 2026
"""

import asyncio
import time

async def process_order(order_name, delay):

    print(f"{order_name} started")
    
    await asyncio.sleep(delay)
    print(f"{order_name} compleated")

    return f"{order_name} Processed Successfully"

async def main():

    orders = [
        ("Order A", 3),
        ("Order B", 5),
        ("Order C", 2),
        ("Order D", 4),
    ]

    start_time = time.perf_counter()

    results = await asyncio.gather(
        *(process_order(name, delay) for name, delay in orders)
    )

    elapsed_time = time.perf_counter() - start_time

    print("Results: ")
    for results in results:
        print(results)

    print(f"Total time: {elapsed_time:.2f} seconds")

if __name__ == "__main__":
    asyncio.run(main())