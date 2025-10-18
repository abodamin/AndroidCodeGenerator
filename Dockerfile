# Specify the base image - we're using Python 3.11 with a slim variant to keep the image size small
FROM python:3.11-slim

# Set the maintainer label to identify who maintains this Docker image
LABEL maintainer="your-email@example.com"

# Set environment variables to optimize Python behavior in containers
# PYTHONDONTWRITEBYTECODE: Prevents Python from writing .pyc files to disk (unnecessary in containers)
ENV PYTHONDONTWRITEBYTECODE=1

# PYTHONUNBUFFERED: Forces Python output to be sent straight to terminal without buffering
# This ensures you see logs in real-time, which is crucial for debugging
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container where all commands will be executed
# This is where your application code will live
WORKDIR /app

# Install system dependencies required for Python packages and PostgreSQL client
# apt-get update: Updates the package list
# apt-get install -y: Installs packages without prompting for confirmation
# --no-install-recommends: Installs only essential packages to keep image size small
# gcc: C compiler needed for some Python packages
# postgresql-client: Allows connection to PostgreSQL databases
# rm -rf /var/lib/apt/lists/*: Cleans up apt cache to reduce image size
RUN apt-get update && apt-get install -y \
    --no-install-recommends \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements file first (before copying all code)
# This leverages Docker's layer caching - dependencies only reinstall if requirements.txt changes
COPY requirements.txt /app/

# Upgrade pip to the latest version to ensure compatibility with all packages
RUN pip install --upgrade pip

# Install Python dependencies from requirements.txt
# --no-cache-dir: Doesn't store the package cache, reducing image size
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire project directory into the container's /app directory
# This includes all your Django application code, templates, static files, etc.
COPY . /app/

# Create a directory for static files collection
# Django's collectstatic command will gather all static files here
RUN mkdir -p /app/staticfiles

# Collect all static files into the staticfiles directory
# --noinput: Runs the command without prompting for user input
# This is necessary for serving static files in production
RUN python manage.py collectstatic --noinput

# Expose port 8000 to allow external connections to the Django development server
# This is the default port Django runs on
EXPOSE 8000

# Create a non-root user for security best practices
# Running containers as root is a security risk
# --system: Creates a system user (not a regular user)
# --group: Creates a group with the same name
RUN addgroup --system django && adduser --system --group django

# Change ownership of the application directory to the django user
# This ensures the django user has permissions to read/write application files
RUN chown -R django:django /app

# Switch to the non-root user for running the application
# All subsequent commands and the container process will run as this user
USER django

# Define the default command to run when the container starts
# This runs Django's development server on all network interfaces (0.0.0.0)
# allowing external connections on port 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
