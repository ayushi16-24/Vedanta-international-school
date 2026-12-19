# VADANTA INTERNATIONAL SCHOOL: Website

Django project for the school website (core version).

## Setup

    python -m venv venv
    source venv/bin/activate        # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py makemigrations core
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/admin for Django Admin.

## Managing content

Programs, news and events, and admission enquiries are managed from Django Admin.
Contact details, address and other school information are placeholders in templates/base.html and should be updated before launch.

## Production notes

Set DJANGO_SECRET_KEY and DJANGO_DEBUG=0, tighten ALLOWED_HOSTS, and serve media and static files through the web server.
