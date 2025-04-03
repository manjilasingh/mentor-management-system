# Use the official Python image
FROM python:3.9

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt /app/

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the backend code, ensuring entrypoint.sh is included
COPY . /app/

# Set correct permissions for the entrypoint script
RUN chmod +x /app/entrypoint.sh

# Fix potential Windows line endings issue
RUN sed -i 's/\r$//' /app/entrypoint.sh

# Expose port 8000 for Django
EXPOSE 8000

# Use the entrypoint script
ENTRYPOINT ["/app/entrypoint.sh"]

CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
