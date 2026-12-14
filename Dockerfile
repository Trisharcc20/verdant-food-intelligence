FROM node:22-slim AS web
WORKDIR /web
COPY frontend/ ./
RUN npm install --ignore-scripts && npm run prepare:vendor && rm -rf node_modules
FROM python:3.12-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PORT=8000
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 && rm -rf /var/lib/apt/lists/*
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt 'pymongo>=4.10,<5'
COPY backend ./backend
COPY data ./data
COPY ml ./ml
COPY rag ./rag
COPY --from=web /web ./frontend
RUN useradd -m verdant && mkdir runtime && chown -R verdant:verdant /app
USER verdant
RUN python -m ml.train
EXPOSE 8000
CMD ["sh","-c","uvicorn backend.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
