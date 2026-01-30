FROM python:3.12-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --target=/app/dependencies -r requirements.txt

FROM python:3.12-slim

WORKDIR /app

COPY --from=builder /app/dependencies /app/dependencies
ENV PYTHONPATH=/app/dependencies

COPY main.py .

ENV APP_ENV=production

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
