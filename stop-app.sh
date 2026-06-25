#!/bin/bash
echo "Stopping app..."
docker stop flask-container mysql-container 2>/dev/null || true
echo "Stopped app."
