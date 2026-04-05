# Use official Python image
FROM python:3.11-slim

WORKDIR /app

# Copy environment and server files
COPY pyproject.toml .
COPY server ./server
COPY my_env ./my_env
COPY openenv.yaml .
COPY inference.py .
COPY README.md .

# Upgrade pip
RUN python -m pip install --upgrade pip

# Install dependencies
RUN pip install openenv-core>=0.6.0 fastapi uvicorn pydantic

# Expose port (required for HF Space)
EXPOSE 7860

# Set server entry point for multi-mode
CMD ["python", "server/app.py"]