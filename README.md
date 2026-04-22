# Billing System

A full-stack billing app using FastAPI + Supabase + HTML/CSS.

## Setup Instructions

### 1. Supabase Setup
1. Go to https://supabase.com and create a new project
2. Open the SQL Editor and run the contents of `schema.sql`
3. Go to Project Settings → API and copy your **Project URL** and **anon/public key**

### 2. Backend Setup
```bash
cd billing-app

# Create virtual environment
python -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Create your .env file
cp .env.example .env
# Edit .env and paste your Supabase URL and KEY
```

### 3. Run the Backend
```bash
uvicorn app.main:app --reload
```
API will be live at: http://localhost:8000
Swagger docs at: http://localhost:8000/docs

### 4. Open the Frontend
Just open `frontend/index.html` in your browser directly (no server needed).

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/create-bill | Create a new bill |
| GET | /api/bills | Get all bills |
| GET | /api/bill/{id} | Get a specific bill |

## Example POST /api/create-bill

```json
{
  "customer_name": "John Doe",
  "phone": "9876543210",
  "date": "2026-04-21",
  "products": [
    { "name": "Widget A", "price": 150.00 },
    { "name": "Widget B", "price": 75.50 }
  ],
  "total": 225.50
}
```

Response:
```json
{
  "success": true,
  "bill_id": 1,
  "customer_id": 1,
  "total": 225.50
}
```
