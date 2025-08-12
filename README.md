# GCP Pub/Sub Board Game Demo

This project demonstrates a real-time, multi-service architecture using Google Cloud Pub/Sub. It simulates a board game store where orders are published to a central topic and processed independently by multiple subscriber services.

## Project Components

The demo consists of three main Python services:

1.  **Publisher Service (`publisher.py`):**
    *   Simulates a stream of incoming orders for board games.
    *   Publishes each order as a message to the `board-game-orders` Pub/Sub topic.

2.  **Shipping Service (`shipping_service.py`):**
    *   A backend service that subscribes to the topic.
    *   "Processes" each order by logging its details to the console, simulating a fulfillment workflow.

3.  **Marketing Dashboard (`dashboard.py`):**
    *   A real-time, local dashboard built with Streamlit.
    *   Subscribes to the same topic to receive order data.
    *   Displays incoming orders in a live-updating table, providing a business intelligence view.

## How It Works

This project showcases the **publish-subscribe model**, where a single publisher can fan out messages to multiple, independent subscribers in parallel. Both the shipping service and the marketing dashboard receive the exact same data from the publisher in real time, without any knowledge of each other.

## Setup and Configuration

Follow these steps to set up and run the demo.

### 1. Google Cloud Project Setup

*   **Create a GCP Project:** If you don't have one, create a new project in the [GCP Console](https://console.cloud.google.com/).
*   **Enable Pub/Sub API:** In your project, navigate to **APIs & Services > Library** and enable the **Cloud Pub/Sub API**.
*   **Create a Service Account:**
    *   Go to **IAM & Admin > Service Accounts**.
    *   Create a new service account (e.g., `pubsub-demo-sa`).
    *   Grant it the **Pub/Sub Editor** role, which includes permissions to publish and subscribe.
    *   Create a JSON key for the service account and download it to your local machine.

### 2. Local Environment Setup

*   **Clone the Repository & Navigate to Directory:**
    ```bash
    git clone <repository-url>
    cd gcp-pubsub-demo
    ```
*   **Set Up a Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate 
    ```
*   **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
*   **Configure Authentication:** Set an environment variable to point to your downloaded service account key.
    ```bash
    export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/keyfile.json"
    ```
*   **Configure Project ID:**
    *   **Option A (Recommended):** Set the `GCP_PROJECT_ID` environment variable.
        ```bash
        export GCP_PROJECT_ID="your-gcp-project-id"
        ```
    *   **Option B:** Alternatively, you can hardcode your project ID by editing the `project_id` variable in `pubsub_demo/config.py`.

### 3. Provision GCP Resources

Run the setup script once to create the Pub/Sub topic and the two required subscriptions (`shipping-subscription` and `marketing-subscription`).

```bash
python setup_topic.py
```

## How to Run the Demo

Open **three separate terminal windows** in the project directory, each with the virtual environment activated.

*   **Terminal 1: Start the Dashboard**
    *   This will launch the Streamlit application in your web browser.
    ```bash
    streamlit run dashboard.py
    ```

*   **Terminal 2: Start the Shipping Service**
    *   This service will listen for messages and print them to the console.
    ```bash
    python shipping_service.py
    ```

*   **Terminal 3: Start the Publisher**
    *   This will begin publishing simulated orders.
    ```bash
    python publisher.py
    ```

As soon as the publisher starts, you will see order details appearing simultaneously in the shipping service terminal and on the Streamlit dashboard in your browser.


## Deploying with Helm

This project includes a Helm chart to simplify deployment to a Kubernetes cluster.

### 1. Build and Push the Docker Image

First, build the Docker image and push it to a container registry (e.g., Google Container Registry).

```bash
# Replace 'your-gcp-project-id' with your actual GCP project ID
export GCP_PROJECT_ID="your-gcp-project-id"
export IMAGE_URI="gcr.io/$GCP_PROJECT_ID/pubsub-demo:latest"

# Build the image
docker build -t $IMAGE_URI .

# Push the image
docker push $IMAGE_URI
```

### 2. Create the Kubernetes Secret

Create a Kubernetes secret from your GCP service account key. This will allow the application to authenticate with Google Cloud.

```bash
kubectl create secret generic gcp-credentials --from-file=key.json=/path/to/your/keyfile.json
```

### 3. Configure the Helm Chart

Update the `pubsub-demo/values.yaml` file with your specific configuration:

*   **image.repository**: Set this to the image URI you just pushed (e.g., `gcr.io/your-gcp-project-id/pubsub-demo`).
*   **gcp.projectId**: Your GCP project ID.
*   **gcp.serviceAccountSecret**: The name of the secret you just created (`gcp-credentials`).

### 4. Deploy the Application

Finally, deploy the application using Helm.

```bash
helm install my-release ./pubsub-demo
```

This will:
1.  Run a one-time setup Job to create the Pub/Sub topic and subscriptions.
2.  Deploy the `publisher`, `subscriber`, `shipping_service`, and `dashboard` services.

### 5. Access the Dashboard

To access the dashboard, use `kubectl port-forward`:

```bash
export POD_NAME=$(kubectl get pods -l "app.kubernetes.io/component=dashboard" -o jsonpath="{.items[0].metadata.name}")
kubectl port-forward $POD_NAME 8050:8050
```

Then, open your browser to `http://127.0.0.1:8050`.
