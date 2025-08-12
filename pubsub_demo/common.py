from google.cloud import pubsub_v1
from . import config

publisher = pubsub_v1.PublisherClient()
subscriber = pubsub_v1.SubscriberClient()

topic_path = publisher.topic_path(config.project_id, config.topic_id)
subscription_path = subscriber.subscription_path(
    config.project_id, config.subscription_id
)