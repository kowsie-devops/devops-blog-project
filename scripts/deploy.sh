#!/bin/bash
set -e

APP_NAME="flask-blog"
IMAGE="${1:?Please provide the Docker image name}"
CONTAINER_NAME="flask-blog"

echo "Pulling Docker image: $IMAGE"
docker pull "$IMAGE"

echo "Stopping existing container..."
docker stop "$CONTAINER_NAME" 2>/dev/null || true
docker rm "$CONTAINER_NAME" 2>/dev/null || true

echo "Starting new container..."
docker run -d \
    --name "$CONTAINER_NAME" \
    -p 5000:5000 \
    -v /home/ec2-user/blog-data:/data \
    --restart unless-stopped \
    "$IMAGE"

echo "Deployment completed."
