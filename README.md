# Smart Expense Tracker API

A REST API built using FastAPI to manage personal expenses.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Delete an expense
- Swagger API Documentation
- Unit Tests

## Project Structure

```
expense-tracker-api/
│
├── src/
├── tests/
├── expenses.json
├── README.md
├── AI_NOTES.md
└── requirements.txt
```

## Installation

```bash
git clone <repository-url>
cd expense-tracker-api

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

## API Documentation

Open:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
py -m pytest
```