#!/bin/bash

echo "Starting application..."

# Remove old containers if they exist
docker rm -f mysql-container flask-container 2>/dev/null || true

# Start MySQL
docker run -d \
  --name mysql-container \
  --network app-network \
  --restart on-failure \
  -e MYSQL_ROOT_PASSWORD=password \
  -e MYSQL_DATABASE=assignment_db \
  -v mysql-data:/var/lib/mysql \
  -p 3306:3306 \
  mysql:8.0

echo "Waiting for MySQL to initialize..."
sleep 20

# Start Flask application
docker run -d \
  --name flask-container \
  --network app-network \
  --restart on-failure \
  -e DB_HOST=mysql-container \
  -e DB_USER=root \
  -e DB_PASSWORD=password \
  -e DB_NAME=assignment_db \
  -p 5000:5000 \
  flask-web-app

echo ""
echo "Application is running!"
echo "Open your browser and visit:"
echo "http://localhost:5000"