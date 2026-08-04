#!/bin/bash

echo "Preparing app..."

# Build the Flask image
docker build -t flask-web-app .

# Create a Docker network (if it doesn't already exist)
docker network create app-network 2>/dev/null || true

# Create a named volume for MySQL data (if it doesn't already exist)
docker volume create mysql-data >/dev/null

echo "Preparation complete."