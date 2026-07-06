FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend ./backend
COPY .env.example ./.env

EXPOSE 8000

CMD ["sh", "-c", "python backend/init_db.py && uvicorn backend.app.main:app --host 0.0.0.0 --port 8000"]
