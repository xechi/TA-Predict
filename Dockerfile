# Gunakan image resmi Python
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .

# Install build dependencies
RUN apt-get update && \
    apt-get install -y build-essential libxml2-dev libxslt-dev libjpeg-dev zlib1g-dev libmagic-dev poppler-utils && \
    pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Salin source code ke dalam container
COPY . .

# Expose port FastAPI
EXPOSE 8000

# Jalankan aplikasi
CMD ["python", "run.py"]
