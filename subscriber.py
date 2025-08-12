from pubsub_demo.common import subscriber, subscription_path


def message_callback(message):
    print(f"Received message: {message.data.decode('utf-8')}")
    message.ack()


def main():
    streaming_pull_future = subscriber.subscribe(
        subscription_path, callback=message_callback
    )
    print(f"Listening for messages on {subscription_path}...")

    # Keep the main thread alive to allow the subscriber to run.
    try:
        streaming_pull_future.result()
    except KeyboardInterrupt:
        streaming_pull_future.cancel()


if __name__ == "__main__":
    main()
