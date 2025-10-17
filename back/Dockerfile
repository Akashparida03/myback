# --- Stage 1: Base Image ---
# Use an official Python slim image. "Slim" images are smaller and more secure
# because they don't include unnecessary system libraries.
FROM python:3.10-slim

# --- Environment Setup ---
# Set the working directory inside the container. All subsequent commands will
# run from this directory.
WORKDIR /app

# Prevent Python from writing .pyc files to disc (improves performance in containers)
ENV PYTHONDONTWRITEBYTECODE 1
# Ensure Python output is sent straight to the terminal without buffering
ENV PYTHONUNBUFFERED 1

# --- Dependency Installation ---
# First, copy only the requirements file. This is a crucial optimization.
# Docker caches this layer. If you don't change your requirements, this step
# will be skipped in future builds, making them much faster.
COPY requirements.txt .
# Install the Python dependencies.
# --no-cache-dir keeps the image size small by not storing the download cache.
RUN pip install --upgrade pip -r requirements.txt

# --- Copy Application Code ---
# Now copy the rest of your application's source code into the container.
# Because this is a separate step, changes to your code won't trigger a
# re-installation of all the dependencies.
COPY . .

# --- Port Exposure ---
# Expose the port the app runs on. Uvicorn's default is 8000.
# This tells Docker that the container listens on this network port.
EXPOSE 8000

# --- Startup Command ---
# This is the command that will be executed when the container starts.
# We use "uvicorn" to run the FastAPI application located in the `main.py` file.
# "--host 0.0.0.0" is ESSENTIAL to make the application accessible from outside the container.
# "--port 8000" specifies the port to listen on.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
