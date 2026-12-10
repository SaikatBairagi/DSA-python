"""
Your tasks:
1. Add all orders to fulfillment_queue using put().
2. Retrieve orders one by one using get().
3. Simulate processing using time.sleep(1).
4. Maintain a dictionary containing processing status for each order.
5. Call task_done() after processing each order.
6. Use join() to wait until all tasks are completed.
"""

from queue import Queue
import time

fulfillment_queue = Queue()
processed_orders = {}

orders = [
    {"orderNo": "Y2001", "shipNode": "9004", "quantity": 2},
    {"orderNo": "Y2002", "shipNode": "9005", "quantity": 5},
    {"orderNo": "Y2003", "shipNode": "9004", "quantity": 1},
    {"orderNo": "Y2004", "shipNode": "9005", "quantity": 3},
    {"orderNo": "Y2005", "shipNode": "9004", "quantity": 4},
]


def prepare_queue():
    for order in orders:
        fulfillment_queue.put(order)


def processing_order():
    while not fulfillment_queue.empty():
        order = fulfillment_queue.get()
        print("Processing order: ", order.get("orderNo"))
        time.sleep(2)
        processed_orders[order.get("orderNo")] = "Completed"
        fulfillment_queue.task_done()


if __name__ == "__main__":
    prepare_queue()
    processing_order()
