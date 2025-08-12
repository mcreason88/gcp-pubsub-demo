# shipping_service.py
import time
import json
from concurrent.futures import TimeoutError
from google.cloud import pubsub_v1
from pubsub_demo import config

if not config.validate_credentials() or not config.validate_project_id():
    exit()

subscriber = pubsub_v1.SubscriberClient(credentials=config.credentials)
subscription_path = subscriber.subscription_path(config.project_id, config.shipping_subscription_id)

def callback(message):
    print(f"Shipping Service received message: {message.message_id}")
    order = json.loads(message.data.decode("utf-8"))
    print(f"Processing shipping for order: {order['order_id']} - {order['product_name']} (Qty: {order['quantity']})")
    print(f"Order data: {order}")
    
    # Acknowledge the message so it's not redelivered
    message.ack()

print(f"Shipping Service is listening for messages on {subscription_path}...")

streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)

try:
    streaming_pull_future.result()
except TimeoutError:
    streaming_pull_future.cancel()
    streaming_pull_future.result()