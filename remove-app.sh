#!/bin/bash
echo "Removing app..."
docker rm -f flask-container mysql-container 2>/dev/null || true
docker network rm app-network 2>/dev/null || true
docker volume rm mysql-data 2>/dev/null || true
echo "Removed app."
