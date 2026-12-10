"""
Your tasks:
1. Process events in FIFO order using popleft().
2. Simulate failure for event IDs in failed_event_ids on their first attempt only.
3. Increment the retry count for failed events.
4. Reinsert failed events at the end of the deque.
5. Allow a maximum of two retries after the initial attempt. If an event fails again beyond this limit, move it to a dead-letter list.
6. Track successfully processed events in a separate list.
"""

from collections import deque

events = deque([
    {"eventId": "E101", "shipmentNo": "S1001", "status": "Created", "retry": 0},
    {"eventId": "E102", "shipmentNo": "S1002", "status": "Packed", "retry": 0},
    {"eventId": "E103", "shipmentNo": "S1003", "status": "Shipped", "retry": 0},
    {"eventId": "E104", "shipmentNo": "S1004", "status": "Cancelled", "retry": 0},
])

failed_event_ids = {"E102", "E104"}
event_copy = events.copy()
event_id = []
# process events in FIFO order
# event_id = [event.get("eventId") for event in events]
# print("Event ID's in FIFO order: ", event_id)

while event_copy:
    e = event_copy.popleft()
    event_id.append(e.get("eventId"))
print("Event ID's in FIFO order: ", event_id)
print("Original Events: ", events)

"""
2. Simulate failure for event IDs in failed_event_ids on their first attempt only.
3. Increment the retry count for failed events.
4. Reinsert failed events at the end of the deque.
"""

copy_events = events.copy()
processed_events = []
dlq = []

while copy_events:
    event = copy_events.popleft()
    if event.get("eventId") not in failed_event_ids:
        processed_events.append(event.get("eventId"))
    elif event.get("retry") == 2:
        dlq.append(event.get("eventId"))
    else:
        event["retry"] = event.get("retry", 0) + 1
        copy_events.append(event)

print("processed_events: ", processed_events)
print("dequq: ", dlq)
