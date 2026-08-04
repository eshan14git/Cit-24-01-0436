Write-Host "Removing app..."
docker rm -f flask-container mysql-container 2>$null
docker network rm app-network 2>$null
docker volume rm mysql-data 2>$null
Write-Host "Removed app."
