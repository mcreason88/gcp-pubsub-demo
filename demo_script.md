# GCP Pub/Sub Board Game Demo - Video Script

## 1. Introduction (0:00-0:45)

**(Camera on speaker)**

"Hello everyone, and welcome to this demonstration of a real-time, multi-service application built with Google Cloud Pub/Sub. My name is [Your Name], and today I'll be walking you through a project that simulates a board game store's order processing system."

"This demo showcases the power of the publish-subscribe pattern, where we have a central stream of events—in this case, board game orders—that are consumed by multiple, independent backend services in real-time. We'll see how a single published message can be fanned out to a backend fulfillment service and a live marketing dashboard simultaneously."

"The entire project is built in Python, uses the GCP Pub/Sub API, and includes a cool real-time dashboard built with Streamlit."

## 2. Code Walkthrough (0:45-3:30)

**(Switch to screen share, showing the VS Code window)**

"Let's start by looking at the code. I have the project open here in VS Code. I'll quickly go over the key files."

### a. Configuration (`pubsub_demo/config.py`)

**(Open `pubsub_demo/config.py`)**

"First, we have our configuration file. This is where we define the core GCP settings. We're pulling the `GCP_PROJECT_ID` from an environment variable for security, but there's a fallback for easy local development. We also define the names for our Pub/Sub topic and subscriptions right here. This makes it easy to manage our resource names in one place."

### b. Setup Script (`setup_topic.py`)

**(Open `setup_topic.py`)**

"Before we can run the demo, we need to provision our GCP resources. I've created a simple setup script for this. This script uses the `google-cloud-pubsub` library to programmatically create our topic, which is called `board-game-orders`, and two subscriptions: one for the shipping service and one for the marketing dashboard. It's idempotent, meaning it checks if the resources already exist before trying to create them, so we can run it multiple times without errors."

### c. The Publisher (`publisher.py`)

**(Open `publisher.py`)**

"Next, let's look at the publisher. This script simulates a stream of incoming orders. It connects to our Pub/Sub topic, and then enters a loop where it generates a random board game order every half-second. Each order is a JSON payload containing an order ID, product name, and quantity. The script then publishes this data to our `board-game-orders` topic. It's a simple but effective way to simulate a real-world event stream."

### d. The Shipping Service (`shipping_service.py`)

**(Open `shipping_service.py`)**

"Now for our first subscriber: the shipping service. This represents a backend fulfillment service. It subscribes to the topic using the `shipping-subscription`. When it receives a message, it executes a callback function. In this callback, it decodes the JSON data and 'processes' the order by printing its details to the console. A crucial step here is `message.ack()`. This acknowledges to Pub/Sub that the message has been successfully processed, so it won't be redelivered."

### e. The Marketing Dashboard (`dashboard.py`)

**(Open `dashboard.py`)**

"Our second subscriber is the marketing dashboard. This is a real-time web app built with Streamlit. It subscribes to the *same* topic using its own `marketing-subscription`. When it receives a message, it adds the order to a queue. The main part of the script is a `while` loop that continuously updates the Streamlit UI, displaying the total orders and a table of the most recent ones. This shows how different services can consume the same data for completely different purposes without interfering with each other."

## 3. Live Demo (3:30-5:30)

**(Arrange three terminal windows side-by-side)**

"Okay, now for the fun part! Let's run the demo. I have three terminals open here, all in the project directory with the virtual environment activated."

### a. Start the Dashboard

"First, in Terminal 1, I'll start the Streamlit dashboard."

```bash
streamlit run dashboard.py
```

**(A browser window should open with the dashboard UI)**

"As you can see, our dashboard is now running and waiting for orders."

### b. Start the Shipping Service

"Next, in Terminal 2, I'll start our backend shipping service."

```bash
python shipping_service.py
```

"This service is now listening for messages on its subscription."

### c. Start the Publisher

"Finally, in Terminal 3, I'll start the publisher to begin sending orders."

```bash
python publisher.py
```

**(Point to the terminals and the browser window as they update)**

"And there it is! As soon as the publisher starts, you can see the order logs appearing in the shipping service terminal. And if we look at our Streamlit dashboard, the exact same orders are appearing in our 'Recent Orders' table in real-time. The total orders metric is climbing as well."

"This perfectly illustrates the fan-out capability of Pub/Sub. One publisher, multiple subscribers, all receiving the same data concurrently and acting on it independently."

## 4. Automated Deployment with Cloud Build (5:30-7:00)

**(Switch to screen share, showing the `cloudbuild.yaml` file)**

"But what about deploying this application? Manually running these services in terminals is great for development, but for a production environment, we want an automated, repeatable process. That's where Google Cloud Build comes in."

**(Show `cloudbuild.yaml`)**

"I've created a `cloudbuild.yaml` file that defines a simple CI/CD pipeline. Let's walk through it."

"The pipeline has four steps:"
"1.  **Build the Docker image:** It uses the standard Docker builder to build our application image using the `Dockerfile` in our project."
"2.  **Push the image:** It then pushes that image to Google Container Registry, tagging it with the commit SHA for versioning."
"3.  **Get GKE credentials:** It authenticates with our GKE cluster, `autopilot-cluster-1`."
"4.  **Deploy with Helm:** Finally, it uses Helm to deploy our application. It upgrades the existing `pubsub-demo` release (or installs it if it doesn't exist) using the Helm chart in the `pubsub-demo` directory. It dynamically sets the image repository and tag to the one we just built, and passes in our GCP Project ID."

**(Switch to the GCP Console, showing the Cloud Build Triggers page)**

"To make this even better, we can set up a trigger in Cloud Build to automatically run this pipeline every time we push a change to our Git repository. For this demo, I'll just trigger it manually."

**(Click "Run trigger")**

"Now, if we go to the build history, we can see our pipeline running. Cloud Build is executing each step we defined in our YAML file. Once this is complete, our entire application—the publisher, the shipping service, and the dashboard—will be running on our GKE cluster."

"This demonstrates how you can go from local development to a fully automated deployment on Google Cloud, ensuring your application is always up-to-date and deployed consistently."

## 5. Conclusion (7:00-7:30)

**(Stop the publisher script. Switch back to camera-on-speaker view.)**

"So, to recap, we've seen how Google Cloud Pub/Sub enables a flexible, decoupled architecture. We had a single publisher and two completely different subscriber applications, and they all received the same information in real-time without any direct communication between them. We also saw how to automate the deployment of this entire stack using Cloud Build and Helm."

"This pattern is incredibly powerful for building scalable, event-driven systems. Thank you for watching!"