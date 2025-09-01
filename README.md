# FastAPI Wallet API

A simple API for managing user wallets and transactions, built with FastAPI and SQLAlchemy.

## Features

*   **List Users:** Fetch details (name, email, phone) and wallet balance for all users.
*   **Update Wallet:** Add or subtract an amount from a user's wallet balance, creating a transaction record.
*   **Fetch Transactions:** Retrieve all wallet transactions for a specific user.
*   **Interactive API Documentation (Swagger UI):** Automatically generated API documentation for easy testing.

## Technologies Used

*   **FastAPI:** Modern, fast (high-performance) web framework for building APIs with Python 3.7+.
*   **Pydantic:** Data validation and settings management using Python type hints.
*   **SQLAlchemy:** Python SQL toolkit and Object Relational Mapper (ORM) that gives developers the full power of SQL.
*   **SQLite:** A simple file-based database used for local development by default. Easily switchable to PostgreSQL or other databases.
*   **Uvicorn:** ASGI server for running FastAPI applications.

## Install dependencies

```
pip install -r requirements.txt
```

## Database Configuration (Optional)
* By default, the application uses an SQLite database (sql_app.db) which will be created automatically.
* If you wish to use PostgreSQL or another database, create a .env file in the wallet_api/ directory and add your database URL.

## Run the application

```
cd D:\fastapi-wallet-api # Or your project root
uvicorn wallet_api.main:app --reload
```
The application will now be running at `http://127.0.0.1:8000`.

## API Documentation (Swagger UI)

Once the application is running, open your web browser and navigate to:
http://127.0.0.1:8000/docs

Here you will find the interactive Swagger UI, allowing you to explore and test all available API endpoints.