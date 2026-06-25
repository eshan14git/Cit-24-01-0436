Write-Host "Stopping app..."
docker stop flask-container mysql-container 2>$null
Write-Host "Stopped app."
