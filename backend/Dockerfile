################################################################################
# Builder: compile wheels and prepare dependencies
################################################################################
FROM python:3.13-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install build tools required to build some Python packages
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./

RUN pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir --target /python-deps -r requirements.txt

# Copy application files after dependencies to maximize cache reuse
COPY . /app

# Ensure dependencies and app are readable/executable by non-root runtime user
RUN chmod -R a+rX /python-deps /app


################################################################################
# Runtime: use distroless minimal Python runtime (non-root)
################################################################################
FROM gcr.io/distroless/python3:nonroot AS runtime

WORKDIR /app

# Copy dependencies and app from builder
COPY --from=builder /python-deps /python-deps
COPY --from=builder /app /app

ENV PYTHONPATH="/python-deps"

# Distroless images are minimal and already run as a non-root user
# Distroless uses its own python entrypoint; provide module args so it runs correctly
CMD ["-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
