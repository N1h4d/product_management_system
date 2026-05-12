# Product Management System

A full-stack Django REST API for managing products, with a clean UI, Swagger docs, and full CRUD support.

---

## Features

- REST API via Django REST Framework (ViewSet + Router)
- Swagger / Redoc API docs (drf-yasg)
- HTML UI — list, add, edit, delete products
- Django Admin panel
- SQLite database (zero config)

---

## Setup & Run

### 1. Clone / unzip the project

```bash
cd product_management_system
```

### 2. Create & activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. (Optional) Create a superuser for admin access

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

---

## URLs

| URL | Description |
|-----|-------------|
| `http://127.0.0.1:8000/` | Product list UI |
| `http://127.0.0.1:8000/products/add/` | Add product UI |
| `http://127.0.0.1:8000/products/<id>/edit/` | Edit product UI |
| `http://127.0.0.1:8000/admin/` | Django admin (`admin` / `admin123`) |
| `http://127.0.0.1:8000/api/docs/` | Swagger API docs |
| `http://127.0.0.1:8000/api/redoc/` | Redoc API docs |

---

## API Endpoints

Base URL: `/api/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/products/` | List all products |
| POST | `/api/products/` | Create a new product |
| GET | `/api/products/{id}/` | Retrieve a product |
| PUT | `/api/products/{id}/` | Fully update a product |
| PATCH | `/api/products/{id}/` | Partially update a product |
| DELETE | `/api/products/{id}/` | Delete a product |

### Product Schema

```json
{
  "id": 1,
  "name": "Wireless Headphones",
  "description": "Premium ANC headphones",
  "price": "249.99",
  "created_at": "2025-01-15T10:30:00Z"
}
```

### Example: Create a product

```bash
curl -X POST http://127.0.0.1:8000/api/products/ \
  -H "Content-Type: application/json" \
  -d '{"name": "New Product", "description": "A great product", "price": "19.99"}'
```

### Example: List all products

```bash
curl http://127.0.0.1:8000/api/products/
```

### Example: Update a product

```bash
curl -X PATCH http://127.0.0.1:8000/api/products/1/ \
  -H "Content-Type: application/json" \
  -d '{"price": "24.99"}'
```

### Example: Delete a product

```bash
curl -X DELETE http://127.0.0.1:8000/api/products/1/
```

---

## Project Structure

```
product_management_system/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3              # auto-created
├── product_management/     # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── products/               # Products app
│   ├── models.py           # Product model
│   ├── serializers.py      # DRF Serializer
│   ├── views.py            # ProductViewSet
│   ├── ui_views.py         # HTML UI views
│   ├── forms.py            # Django form
│   ├── admin.py            # Admin config
│   └── migrations/
└── templates/
    ├── base.html
    └── products/
        ├── product_list.html
        └── product_form.html
```
