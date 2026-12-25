FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    DT147_LOCAL_ONLY=true

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    make \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and project files
COPY pyproject.toml requirements.txt requirements.lock ./
RUN pip install --upgrade pip && \
    pip install -r requirements.txt && \
    pip install -e .

# Copy source and documentation
COPY . .

CMD ["python", "-m", "pytest"]
