# Use Python 3.10 slim image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy application code
COPY . /app

# Install necessary packages (e.g., Chrome, Chromedriver, Selenium)
RUN apt-get update && apt-get install -y wget unzip && \
    wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb && \
    apt-get install -y ./google-chrome-stable_current_amd64.deb && \
    rm google-chrome-stable_current_amd64.deb && \
    apt-get clean

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create volume mount point for current directory
VOLUME ["/app"]

# Define the command to run your script
CMD ["python", "main.py"]

# Build: docker build -t go-selenium .
# mount: docker run -v ${pwd}:/app go-selenium
# docker start with volume: docker run -v ${pwd}:/app go-selenium