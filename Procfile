web: python manage.py migrate --noinput && python manage.py collectstatic --noinput && gunicorn Asosiy.wsgi --bind 0.0.0.0:${PORT:-8080}
