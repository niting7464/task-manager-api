# Quick Setup Guide

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Run Migrations (Create Database Tables)

```bash
# Create migration files (if any changes to models)
python manage.py makemigrations

# Apply migrations to create database tables
python manage.py migrate
```

**Note:** Migrations already exist in `tasks/migrations/`. You just need to run `python manage.py migrate` to apply them.

## Step 3: Create Admin User (Optional)

```bash
python manage.py createsuperuser
```

Access admin panel at: http://127.0.0.1:8000/admin/

## Step 4: Start the Server

```bash
python manage.py runserver
```

API will be available at: `http://127.0.0.1:8000/`

## Step 5: Test the API

Visit: http://127.0.0.1:8000/api/docs/ for interactive API documentation

## Troubleshooting

**"no such table" error:**
- Run: `python manage.py migrate`

**"Module not found" error:**
- Activate virtual environment: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

**Port already in use:**
- Use different port: `python manage.py runserver 8001`
