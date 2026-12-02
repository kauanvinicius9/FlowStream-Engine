## FlowStream-Engine Project Documentation

## Overview

**FlowStream-Engine** is a full-stack application developed for managing and executing manuals and process steps. The system has a robust backend built on **Django / Django REST Framework** and a modern reactive frontend built on **React**, **TypeScript** and **Vite**.

---

## Execution Instructions

1. Navigate to the backend folder:

 ```bash
cd FlowStream-Engine/backend
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply the migrations to the database:

```bash
python manage.py migrate
```

4. (Optional) Populate the database with initial data:

```bash
python manage.py seed_db
```

5. Start the Django server:

```bash
python manage.py runserver
```

## How to Use API

### Endpoints

Base

`http://127.0.0.1:8000/api/`

```json
HTTP 200 OK
Allow: GET, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept
{
    "definitions": "http://127.0.0.1:8000/api/definitions/",
    "executions": "http://127.0.0.1:8000/api/executions/"
}
```

---

Definitions

`http://127.0.0.1:8000/api/definitions/`

```json
HTTP 200 OK
Allow: GET, POST, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

[
    {
        "id": 1,
        "steps": [],
        "name": "name_test",
        "description": "description_test"
    },
    {
        "id": 2,
        "steps": [],
        "name": "test 02",
        "description": "testing FlowStream Engine API - api/definitions | POST Method"
    },
    {
        "id": 3,
        "steps": [],
        "name": "name example",
        "description": "description example"
    }
]
```

in `definitions`, you can input **name** and **description** and choose two types of visualizations: **Raw data** or **HTML form**. after, click on the **POST** button.

Look for ID on the definitions endpoint

`http://127.0.0.1:8000/ap/definitions/{id}`

```json
HTTP 200 OK
Allow: GET, PUT, PATCH, DELETE, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

{
    "id": 3,
    "steps": [],
    "name": "name example",
    "description": "description example"
}
```

Here, you can change name and / or description on the **PUT** button, and delete data on the **DELETE** button.

---

Executions

`http://127.0.0.1:8000/api/executions/`

```json
HTTP 200 OK
Allow: GET, POST, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

[
    {
        "id": 1,
        "logs": [],
        "status": "Running",
        "payload": null,
        "started_at": "2026-12-01T12:27:08.410261Z",
        "definition": 1,
        "current_step": null
    },
    {
        "id": 2,
        "logs": [],
        "status": "Completed",
        "payload": null,
        "started_at": "2026-12-01T12:31:04-820607Z",
        "definition": 2,
        "current_step": null
    }
]
```

In `executions`, you can choose **Status**, **Payload**, **Definition**, and **Current step**.

- Status:
    - Em execução;
    - Concluído;
    - Falhou;
    - Pausado.

- Payload: null;

- Definition: 
    - name_test;
    - test_02.

- Current step: ------

Look for ID on the executions endpoint

`http://127.0.0.1:8000/ap/executions/{id}`

```json
HTTP 200 OK
Allow: GET, PUT, PATCH, DELETE, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

{
    "id": 2,
    "logs": [],
    "status": "Completed",
    "payload": null,
    "started_at": "2026-12-01T12:31:04.820607Z",
    "definition": 2,
    "current_step": null
}
```

Here, you can change name and / or description on the **PUT** button, and delete data on the **DELETE** button.