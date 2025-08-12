# publisher.py
import time
import json
import random
from google.cloud import pubsub_v1
from pubsub_demo import config

if not config.validate_credentials() or not config.validate_project_id():
    exit()

publisher = pubsub_v1.PublisherClient(credentials=config.credentials)
topic_path = publisher.topic_path(config.project_id, config.topic_id)

product_names = ["Catan", "Ticket to Ride", "Pandemic", "Gloomhaven", "Risk", "Dominion"]

print("Starting publisher...")

for i in range(100):
    order_id = f"order-{i+1}"
    product = random.choice(product_names)
    quantity = random.randint(1, 3)
    
    order_data = {
        "order_id": order_id,
        "product_name": product,
        "quantity": quantity,
        "timestamp": time.time()
    }
    
    data = json.dumps(order_data).encode("utf-8")
    
    future = publisher.publish(topic_path, data)
    print(f"Published order {order_id}. Message ID: {future.result()}")
    
    time.sleep(0.5) # Simulate a new order every 0.5 seconds

print("Finished publishing orders.")
