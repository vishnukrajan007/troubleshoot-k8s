# Use official Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy app code
COPY app.py .

# Install Flask
RUN pip install flask

# Expose port your app runs on
EXPOSE 5000

# Run the application
CMD ["python", "app.py"]
