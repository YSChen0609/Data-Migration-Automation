@echo off
echo Starting Selenium Grid with visual browser support...

REM Start the Docker Compose services
docker-compose up -d selenium-hub chrome

echo Waiting for Selenium Grid to be ready...
timeout /t 10 /nobreak > nul

echo.
echo Selenium Grid is running!
echo Hub URL: http://localhost:4444
echo VNC Viewer: http://localhost:7900 (password: secret)
echo.
echo To view the browser in action:
echo 1. Open http://localhost:7900 in your web browser
echo 2. Enter password: secret
echo 3. Run your Python script: docker-compose run --rm python-app
echo.
echo To stop the services: docker-compose down
echo.
pause
