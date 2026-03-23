FROM python:3.12-slim

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
       libpq-dev gcc curl \
    && rm -rf /var/lib/apt/lists/*

# Python dependencies (cache layer)
COPY requirements.txt .
COPY requirements/ requirements/
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p logs staticfiles

# collectstatic — build vaqtida dummy env
# DATABASE_URL=sqlite → sslmode qo'llanmaydi (production.py da postgres tekshiriladi)
RUN SECRET_KEY=dummy-build-key-at-least-50-chars-long-xxxxxxxxxxxxxxx \
    DJANGO_SETTINGS_MODULE=config.settings.production \
    DATABASE_URL=sqlite:////tmp/dummy.db \
    ALLOWED_HOSTS=localhost \
    FRONTEND_URL=http://localhost:3000 \
    python manage.py collectstatic --noinput

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=3 \
    CMD curl -f http://localhost:8000/api/products/ || exit 1

# Railway railway.toml startCommand dan override qiladi
CMD ["gunicorn", "-c", "gunicorn.conf.py", "config.wsgi:application"]
