# Notes REST API

A secure REST API for managing personal notes, built with Django and Django REST Framework. Users authenticate with JWT tokens and can create, read, update, and delete their own notes.

---

## Tech Stack

- **Python 3**
- **Django 6**
- **Django REST Framework**
- **djangorestframework-simplejwt**
- **SQLite** (development)

---

## Features

- JWT-based authentication (access + refresh tokens)
- Per-user note isolation — users can only access their own notes
- Full CRUD operations on notes
- RESTful API design

---

## Project Structure

```
notesapi-project/
├── notesapi/           # Django project (settings, urls)
│   ├── settings.py
│   └── urls.py
├── notes/              # Notes app
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
└── manage.py
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/SonsoriIssah/notes-rest-api.git
cd notes-rest-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
./venv/scripts/activate.ps1

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Create a superuser

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

---

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/token/` | Login and receive JWT access + refresh tokens |
| POST | `/api/token/refresh/` | Refresh an expired access token |

### Notes

All notes endpoints require the `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/notes/` | List all notes for the authenticated user |
| POST | `/notes/` | Create a new note |
| GET | `/notes/<id>/` | Retrieve a single note |
| PUT | `/notes/<id>/` | Update a note |
| DELETE | `/notes/<id>/` | Delete a note |

---

## Usage Example (PowerShell)

**Get a token:**
```powershell
$response = Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/token/" `
  -Method POST `
  -ContentType "application/json" `
  -Body '{"username": "admin", "password": "yourpassword"}'

$token = ($response.Content | ConvertFrom-Json).access
```

**Create a note:**
```powershell
Invoke-WebRequest -Uri "http://127.0.0.1:8000/notes/" `
  -Method POST `
  -ContentType "application/json" `
  -Headers @{Authorization="Bearer $token"} `
  -Body '{"title": "My Note", "content": "Hello world"}'
```

---

## Data Model

### Note
| Field | Type | Description |
|-------|------|-------------|
| id | Integer | Auto-generated primary key |
| title | CharField | Required, max 250 characters |
| content | CharField | Optional, max 10000 characters |
| user | ForeignKey | Linked to the authenticated user |
| created_at | DateTimeField | Set automatically on creation |
| updated_at | DateTimeField | Updated automatically on save |

---

## What I Learned

- How Django's MTV architecture works in practice
- Building class-based API views with Django REST Framework
- Implementing JWT authentication from scratch
- Writing serializers with read-only fields
- How Django's ORM handles filtering and single-object lookups
- Connecting app-level and project-level URL configurations
- Testing REST APIs with PowerShell's `Invoke-WebRequest`

---

## Future Improvements

- Add search and filter functionality for notes
- Implement note categories/tags
- Add pagination for large note lists
- Switch to PostgreSQL for production
- Write automated tests with Django's test client
- Deploy to AWS or Render

---

## Author

**Issah Sonsori Abdul-Wasiu**  
BSc Computer Science, KNUST, Class of 2028  
[GitHub](https://github.com/SonsoriIssah) · [LinkedIn](https://linkedin.com/in/SonsoriIssah)

## Running Tests

Install dependencies:
```bash
pip install pytest-django
```

Run all tests:
```bash
pytest -v
```

Run a specific file:
```bash
pytest notes/test_notes.py -v
```