## FlowStream-Engine Project Documentation

## Overview

**FlowStream-Engine** is a full-stack application developed for managing and executing manuals and process steps. The system has a robust backend built on **Django / Django REST Framework** and a modern reactive frontend built on **React**, **TypeScript** and **Vite**.

---

## Execution Instructions

### Backend Configuration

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

### Frontend Configuration

1. In a new terminal, navigate to the frontend folder:

```bash
cd FlowStream-Engine/frontend
```

2. Install Node.js dependencies:

```bash
npm install
```

3. Start the Vite development server:

 ```bash
npm run dev
```
