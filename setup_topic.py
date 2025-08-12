# setup_topic.py
from google.cloud import pubsub_v1
from google.api_core import exceptions
from pubsub_demo import config
import google.auth

def setup_gcp_resources():
    if not config.validate_credentials() or not config.validate_project_id():
        exit()
        
    publisher = pubsub_v1.PublisherClient(credentials=config.credentials)
    subscriber = pubsub_v1.SubscriberClient(credentials=config.credentials)
    topic_path = publisher.topic_path(config.project_id, config.topic_id)
    shipping_subscription_path = subscriber.subscription_path(config.project_id, config.shipping_subscription_id)
    marketing_subscription_path = subscriber.subscription_path(config.project_id, config.marketing_subscription_id)

    print(f"Creating topic: {topic_path}")
    try:
        publisher.create_topic(request={"name": topic_path})
        print(f"✅ Topic '{config.topic_id}' created successfully.")
    except exceptions.AlreadyExists:
        print(f"⚠️ Topic '{config.topic_id}' already exists.")
    except Exception as e:
        print(f"❌ An error occurred creating the topic: {e}")
        raise

    print(f"\nCreating subscription: {shipping_subscription_path} for topic {config.topic_id}")
    try:
        subscriber.create_subscription(
            request={"name": shipping_subscription_path, "topic": topic_path}
        )
        print(f"✅ Subscription '{config.shipping_subscription_id}' created successfully.")
    except exceptions.AlreadyExists:
        print(f"⚠️ Subscription '{config.shipping_subscription_id}' already exists.")
    except Exception as e:
        print(f"❌ An error occurred creating the shipping subscription: {e}")
        raise

    print(f"\nCreating subscription: {marketing_subscription_path} for topic {config.topic_id}")
    try:
        subscriber.create_subscription(
            request={"name": marketing_subscription_path, "topic": topic_path}
        )
        print(f"✅ Subscription '{config.marketing_subscription_id}' created successfully.")
    except exceptions.AlreadyExists:
        print(f"⚠️ Subscription '{config.marketing_subscription_id}' already exists.")
    except Exception as e:
        print(f"❌ An error occurred creating the marketing subscription: {e}")
        raise

    print("\n✨ GCP Pub/Sub setup complete.")

if __name__ == "__main__":
    if config.validate_project_id():
        setup_gcp_resources()
