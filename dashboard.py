# dashboard.py
import streamlit as st
import pandas as pd
from google.cloud import pubsub_v1
import json
import time
from collections import deque
import threading
from pubsub_demo import config

if not config.validate_credentials() or not config.validate_project_id():
    st.error("🚨 ERROR: Google Cloud credentials or Project ID are not configured. Please check the console output.")
    st.stop()

subscriber = pubsub_v1.SubscriberClient(credentials=config.credentials)
subscription_path = subscriber.subscription_path(config.project_id, config.marketing_subscription_id)

MAX_ORDERS = 50
orders_queue = deque(maxlen=MAX_ORDERS)

def listen_for_messages():
    def callback(message):
        try:
            order = json.loads(message.data.decode("utf-8"))
            orders_queue.appendleft(order)
            message.ack()
        except Exception as e:
            print(f"Error processing message: {e}")
            message.nack()
    
    streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)
    print(f"Dashboard is listening for messages on {subscription_path}...")
    try:
        streaming_pull_future.result()
    except Exception as e:
        print(f"Listening thread stopped: {e}")

thread = threading.Thread(target=listen_for_messages, daemon=True)
thread.start()

# --- Streamlit UI Code ---
st.set_page_config(layout="wide")

st.title("GCP Pub/Sub Board Games Product Dashboard")

st.write(
    "This real-time dashboard shows incoming orders from the `board-game-orders` Pub/Sub topic."
)

col1, col2 = st.columns(2)
with col1:
    total_orders_metric = st.metric("Total Orders Received", 0)
with col2:
    placeholder_status = st.empty()


recent_orders_table_placeholder = st.empty()

while True:
    # Update the dashboard UI with the latest data from the queue
    total_orders_metric.metric("Total Orders Received", len(orders_queue))
    placeholder_status.info(f"Dashboard Status: Listening for orders... Last update: {time.strftime('%H:%M:%S')}")

    if orders_queue:
        df = pd.DataFrame(list(orders_queue))
        df = df.reindex(columns=["order_id", "product_name", "quantity", "timestamp"])
        df['timestamp'] = pd.to_datetime(df['timestamp'], unit='s')
        
        with recent_orders_table_placeholder.container():
            st.write("### Recent Orders")
            st.dataframe(df)
    else:
        with recent_orders_table_placeholder.container():
            st.write("Waiting for orders...")

    time.sleep(1) # Refresh the UI every second