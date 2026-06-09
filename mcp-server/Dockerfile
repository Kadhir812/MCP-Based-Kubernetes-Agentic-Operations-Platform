FROM python:3.13-slim AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir --target /python-deps -r requirements.txt

COPY . .

RUN chmod -R a+rX /python-deps /app


FROM gcr.io/distroless/python3:nonroot AS runtime

WORKDIR /app

COPY --from=builder /python-deps /python-deps
COPY --from=builder /app /app

ENV PYTHONPATH="/python-deps"

EXPOSE 8001

CMD ["server.py"]
