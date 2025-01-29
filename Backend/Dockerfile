# Use the official Python image
FROM python:3.9

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt /app/

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the backend code
COPY . /app/

# Expose port 8000 for Django
EXPOSE 8000

# Run migrations (optional if you want Django to create tables — but note your init.sql also handles it)
# Then run the server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
