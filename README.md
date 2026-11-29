# Task Manager API

A simple REST API for creating and managing tasks with Python and SQLite.

## Features

- Task creation
- Task listing
- Task completion
- Persistent database storage
- JSON requests and responses

## Tech Stack

- Python
- SQLite
- REST API
- JSON
- GitHub Actions

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks | List tasks |
| POST | /tasks | Create a task |
| PATCH | /tasks/{id} | Complete a task |

## Getting Started

Requires Python 3.10 or later.

```bash
python app.py
```

The server runs locally at:

http://127.0.0.1:8000

## Running Tests

```bash
python -m unittest -v
```

## Project Status

Local API focused on task management and database operations. Authentication is not implemented yet.
