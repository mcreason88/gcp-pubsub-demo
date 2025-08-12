import os
import google.auth
from google.auth.exceptions import DefaultCredentialsError

def _get_credentials():
    # The path to the credentials file, which should be in the project root.
    creds_path = "local_credentials.json"

    if os.path.exists(creds_path):
        try:
            credentials, project_id = google.auth.load_credentials_from_file(creds_path)
            print(f"✅ Successfully loaded credentials from: {creds_path}")
            return credentials, project_id
        except Exception as e:
            print(f"❌ Failed to load credentials from {creds_path}: {e}")
            return None, None
    else:
        print(f"❌ CRITICAL: Credential file not found at '{creds_path}'.")
        print("Please copy your 'application_default_credentials.json' to the project root and rename it.")
        return None, None

# --- Core Configuration ---
credentials, project_id = _get_credentials()

if not project_id:
    project_id = os.environ.get("GCP_PROJECT_ID", "pubsub-kcdc2025")
    print(f"⚠️ WARNING: Could not determine Project ID. Using fallback: '{project_id}'.")

# --- Pub/Sub Topic & Subscription Configuration ---
topic_id = os.environ.get("GCP_PUBSUB_TOPIC_ID", "board-game-orders")
shipping_subscription_id = os.environ.get("GCP_SHIPPING_SUBSCRIPTION_ID", "shipping-subscription")
marketing_subscription_id = os.environ.get("GCP_MARKETING_SUBSCRIPTION_ID", "marketing-subscription")

# --- Validation ---
def validate_project_id():
    if not project_id or project_id == "your-gcp-project-id":
        print("🚨 ERROR: Please replace 'your-gcp-project-id' in 'config.py' or set the GCP_PROJECT_ID environment variable.")
        return False
    return True

def validate_credentials():
    if not credentials:
        print("🚨 ERROR: Google Cloud credentials are not available.")
        return False
    return True