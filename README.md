# DreamMotors

DreamMotors is a Django-powered used-bike showroom website with an admin panel for managing inventory.

## Features

- Public homepage, collection page, bike detail page, and about page
- Django admin for adding and managing bike listings
- Bike details including price, km driven, year, engine capacity, fuel type, ownership, and location
- Image upload support from the admin panel
- Seeded sample inventory for local development

## Tech Stack

- Python 3.11
- Django 5.2
- Pillow
- SQLite for local development

## Run Locally

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/admin/`
