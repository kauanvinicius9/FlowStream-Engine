## Technical Documentation - FlowStream Engine

## Overview

**FlowStream-Engine** is a full-stack application developed for managing and executing manuals and process steps. The system has a robust backend built on **Django / Django REST Framework** and a modern reactive frontend built on **React**, **TypeScript** and **Vite**.

---

## Execution Instructions

1. Navigate to the backend folder:

 ```powershell
cd FlowStream-Engine/backend
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Apply the migrations to the database:

```powershell
python manage.py migrate
```

4. (Optional) Populate the database with initial data:

```powershell
python manage.py seed_db
```

5. Start the Django server:

```powershell
python manage.py runserver
```

## How to Use API

### Endpoints

API Doc (Swagger UI)

`http://127.0.0.1:8000/docs/`

Base

`http://127.0.0.1:8000/api/`


Definitions

`http://127.0.0.1:8000/api/definitions/`


Look for ID on the definitions endpoint

`http://127.0.0.1:8000/ap/definitions/{id}`


Executions

`http://127.0.0.1:8000/api/executions/`

Look for ID on the executions endpoint

`http://127.0.0.1:8000/ap/executions/{id}`
