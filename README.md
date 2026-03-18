# PO Management System

## How to Run

### 1. Start the Backend
cd backend
venv\Scripts\activate
python -m uvicorn main:app --reload

### 2. Open Frontend
Open frontend/dashboard.html in your browser

### 3. API Docs
Visit http://localhost:8000/docs

## Database Design
- vendors — supplier info with ratings
- products — catalog with SKU and pricing  
- purchase_orders — links vendors to orders with status
- po_items — line items linking products to orders

## Business Logic
- 5% tax is automatically applied server side
- Reference numbers are auto generated (PO-XXXXXXXX)
- Orders support multiple product rows

## Tech Stack
- Backend: Python, FastAPI, SQLAlchemy
- Database: PostgreSQL
- Frontend: HTML, Bootstrap 5, Vanilla JS