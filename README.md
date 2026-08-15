# Inventory Management System

Simple Django REST Framework assignment project.

## Features
- Custom User model with AbstractUser
- Custom User Manager
- User Profile view/update
- Customer CRUD
- Category CRUD
- Product CRUD
- Invoice CRUD
- Serializer field-level validation
- Custom permissions
- Invoice summary report

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Copy `.env.example` to `.env` before running.

## API
- GET/PATCH `/api/profile/`
- `/api/categories/`
- `/api/customers/`
- `/api/products/`
- `/api/invoices/`
- GET `/api/reports/invoice-summary/`
- `/admin/`
- `/api-auth/login/`

Only managers/admins can create, update, or delete products and invoices.
