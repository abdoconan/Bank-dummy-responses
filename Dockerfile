FROM python:3.10-slim

# Install Poetry
RUN pip install poetry

# Set working directory
WORKDIR /app

# Copy dependency files
COPY pyproject.toml ./

# Install dependencies
RUN poetry config virtualenvs.create false \
    && poetry install --no-root
# Copy app
COPY app/ ./app/

# Expose port
EXPOSE 5015

# Run app
CMD ["python", "app/main.py"]