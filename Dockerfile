# Use the official Python image.
FROM python:3.9-slim

# Set the working directory.
WORKDIR /app

# Copy the requirements file.
COPY requirements.txt .

# Install the dependencies.
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code.
COPY . .

# Make the run script executable.
RUN chmod +x /app/run.sh

# Set the entrypoint. The command to run will be passed as an argument.
ENTRYPOINT ["/app/run.sh"]

# Default command can be overridden in the Helm chart.
CMD ["setup"]