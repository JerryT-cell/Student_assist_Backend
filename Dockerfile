FROM python:3.12

# Set working directory to /app
WORKDIR /app

# Update package lists and install any system dependencies if needed
RUN apt update && apt install -y build-essential

# Copy requirements.txt first for better caching
COPY ./requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# (Optional) Expose port 5500 (useful for documentation, not required for Docker)
EXPOSE 5500

# Set environment variables if needed
# COPY .env .env

# Ensure the server binds to 0.0.0.0
ENTRYPOINT ["python"]
CMD ["run.py"]