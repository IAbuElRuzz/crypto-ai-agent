FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install virtualenv and create a virtual environment
RUN pip install --no-cache-dir virtualenv \
    && virtualenv venv

# Activate virtual environment and install dependencies
COPY requirements.txt .
RUN . venv/bin/activate && pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .


# Use virtual environment explicitly when running Uvicorn
CMD ["./venv/bin/uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9000"]
