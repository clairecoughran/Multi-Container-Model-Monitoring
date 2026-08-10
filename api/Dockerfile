FROM python:3.11

# Set the working directory inside the container
WORKDIR /api

# Copy only the requirements first
COPY requirements.txt .

# Install Python packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy everything from the fastapi folder
COPY . .

# Create the logs directory
RUN mkdir -p /api/logs

# Tell Docker this application listens on port 8000
EXPOSE 8000

# Start the FastAPI server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]