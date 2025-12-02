# Task Manager API

A simple RESTful API for managing tasks with user authentication. Built with Django and Django REST Framework.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Migrations (Create Database Tables)
```bash
# Create migration files if needed
python manage.py makemigrations

# Apply migrations to create database tables
python manage.py migrate
```

**Note:** Migration files already exist. You just need to run `python manage.py migrate` to create the database tables.

### 3. Start Server
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## API Documentation

- **Swagger UI**: http://127.0.0.1:8000/api/docs/
- **ReDoc**: http://127.0.0.1:8000/api/redoc/

## How to Use

### Step 1: Register or Login

**Register:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "email": "alice@example.com",
    "password": "pass1234",
    "password2": "pass1234"
  }'
```

**Login:**
```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alice",
    "password": "pass1234"
  }'
```

**Response:** You'll get a `token` - copy it!

### Step 2: Use Your Token

Replace `YOUR_TOKEN_HERE` with the token from Step 1 in all requests below.

## API Endpoints

### Authentication

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/auth/register/` | POST | Register a new user |
| `/api/auth/login/` | POST | Login and get token |
| `/api/auth/me/` | GET | Get current user info |

### Tasks (Require Authentication)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/tasks/` | GET | List all your tasks |
| `/api/tasks/` | POST | Create a new task |
| `/api/tasks/{id}/` | GET | Get a specific task |
| `/api/tasks/{id}/` | PUT | Update a task |
| `/api/tasks/{id}/` | DELETE | Delete a task |

### Users

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/users/` | GET | List all users |

## Example Requests

### Create a Task
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "completed": false
  }'
```

**Response:**
```json
{
  "message": "Task created successfully",
  "task": {
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs",
    "completed": false,
    "created_at": "2024-12-02T10:00:00Z",
    "updated_at": "2024-12-02T10:00:00Z",
    "user": {...}
  }
}
```

### List All Tasks
```bash
curl -X GET http://127.0.0.1:8000/api/tasks/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### Update a Task
```bash
curl -X PUT http://127.0.0.1:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -d '{
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, cheese",
    "completed": true
  }'
```

**Response:**
```json
{
  "message": "Task updated successfully",
  "task": {...}
}
```

### Delete a Task
```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

**Response:**
```json
{
  "message": "Task deleted successfully"
}
```

### Get Current User Info
```bash
curl -X GET http://127.0.0.1:8000/api/auth/me/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### List All Users
```bash
curl -X GET http://127.0.0.1:8000/api/users/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

## Important Notes

- **All task endpoints require authentication** - Use `Authorization: Token YOUR_TOKEN` header
- **Users can only access their own tasks** - You can't see or modify other users' tasks
- **Empty task list** - If you have no tasks, you'll see: `{"message": "No tasks found. Create your first task to get started!", "tasks": []}`

## Running Tests

```bash
python manage.py test
```

## Project Structure

```
Zippe_Assignment/
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── taskmanager/          # Main project settings
│   ├── settings.py
│   └── urls.py
└── tasks/                # Tasks app
    ├── models.py         # Task model
    ├── views.py          # API endpoints
    ├── serializers.py    # Data serialization
    └── urls.py           # URL routes
```

## Task Model Fields

- `id` - Auto-generated unique ID
- `title` - Task title (required)
- `description` - Task description (optional)
- `completed` - Completion status (true/false)
- `created_at` - When task was created
- `updated_at` - When task was last updated
- `user` - Owner of the task

## Need Help?

1. Check the interactive API docs at: http://127.0.0.1:8000/api/docs/
2. Make sure your token is included in the Authorization header
3. Ensure the server is running: `python manage.py runserver`
