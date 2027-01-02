# house-control-website
Provides backend and frontend functionality for house control website

django-admin startproject house_control .

python manage.py startapp app
python manage.py migrate
python manage.py runserver

python manage.py makemigrations app
python manage.py migrate app
python manage.py createsuperuser

pip install djangorestframework django-cors-headers

Secret key: set the environment variable `DJANGO_SECRET_KEY`. Without it, every start makes a new random key.

Database: `python manage.py migrate` creates `db.sqlite3`. It is not committed, because it holds user data.
