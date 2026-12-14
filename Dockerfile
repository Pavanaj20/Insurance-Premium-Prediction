# Use Python 3.11 as Base Image
FROM python:3.12-slim

# Set Working Directory
WORKDIR /my-project

# Copy Requirements aand Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#Copy rest of the application code
COPY . .

#Expose the application port
EXPOSE 8000

#Command to Start FastAPI application
CMD ["uvicorn", "ml-api-app:app", "--host", "0.0.0.0", "--port", "8000"]
