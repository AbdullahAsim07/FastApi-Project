
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY Backend.py .
COPY database.py .

RUN mkdir -p /app/data

ENV DATABASE_PATH=/app/data/inventory.db

EXPOSE 8000

CMD ["uvicorn", "Backend:app", "--host", "0.0.0.0", "--port", "8000"]
