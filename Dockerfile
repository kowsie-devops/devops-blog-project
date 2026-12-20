FROM python:3.11-slim

WORKDIR /app

COPY app/ ./app/

RUN pip install --no-cache-dir -r app/requirements.txt

ENV DB_PATH=/data/blog.db

RUN mkdir -p /data

EXPOSE 5000

CMD ["gunicorn", "--chdir", "app", "--bind", "0.0.0.0:5000", "app:app"]
