# Railway Travel and Booking Management System

A FastAPI web app for searching trains, checking seat availability, and managing bookings.

## Requirements

- Python 3.10 or newer
- MySQL

## Setup

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create the MySQL database and tables by running `schema.sql`. To load the sample data, run `seed.sql` afterward.

4. Create a `.env` file in the project root with a session secret:

   ```env
   SESSION_SECRET_KEY=replace-with-a-long-random-secret
   ```

   The app connects to MySQL on `localhost:3306` using the `railway_management_system` database. Update the connection URL in `app/db.py` if your local MySQL credentials or address differ.

## Run

Start the development server from the project root:

```powershell
uvicorn app.main:app --reload
```

Open <http://127.0.0.1:8000> in your browser. The interactive API docs are at <http://127.0.0.1:8000/docs>.

## Tests

Install the development dependencies and run the test suite:

```powershell
pip install -r requirements-dev.txt
pytest
```
