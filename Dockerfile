# Tablet back end. Build context: this folder.
FROM python:3.8-slim-bookworm
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements-docker.txt ./
RUN pip install --no-cache-dir -r requirements-docker.txt
COPY . .
RUN useradd --create-home app && mkdir /data && chown app /data
USER app
ENV DB_PATH=/data/db.sqlite3
EXPOSE 8000
# The tables are created first, with the app's own threads off because they read those tables
CMD ["sh", "-c", "APP_THREADS=0 python manage.py migrate && exec python manage.py runserver --noreload 0.0.0.0:8000"]
