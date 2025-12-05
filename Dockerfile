# Base image
FROM python:3.10-slim

WORKDIR /app

# Install dependencies (excluding Windows-specific packages)
COPY requirements.txt .
RUN grep -vE '^(pywin32|pywinpty|pyreadline)' requirements.txt > requirements-docker.txt && \
    pip install --no-cache-dir -r requirements-docker.txt

# Copy project
COPY . .

# Expose default FastAPI port
EXPOSE 8000

# Default command (can be overridden in docker-compose)
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
