Write-Host "Starting application..."

# Remove old containers if they exist
docker rm -f mysql-container flask-container 2>$null

# Start MySQL
docker run -d `
  --name mysql-container `
  --network app-network `
  --restart on-failure `
  -e MYSQL_ROOT_PASSWORD=password `
  -e MYSQL_DATABASE=assignment_db `
  -v mysql-data:/var/lib/mysql `
  -p 3306:3306 `
  mysql:8.0

Write-Host "Waiting for MySQL to initialize..."
Start-Sleep -Seconds 20

# Start Flask application
docker run -d `
  --name flask-container `
  --network app-network `
  --restart on-failure `
  -e DB_HOST=mysql-container `
  -e DB_USER=root `
  -e DB_PASSWORD=password `
  -e DB_NAME=assignment_db `
  -p 5000:5000 `
  flask-web-app

Write-Host ""
Write-Host "Application is running!"
Write-Host "Open your browser and visit:"
Write-Host "http://localhost:5000"
