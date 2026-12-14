
# Use the official Python image
FROM python:3.13.0-alpine3.20

# Set the working directory
WORKDIR /app

# Copy the Python script into the container
COPY sum.py .

# Keep the container running for Jenkins
CMD ["tail", "-f", "/dev/null"]
