# Traffic Safety Management System — Flask + MySQL (Mini Project)

## 1) Prerequisites
- Python 3.10+
- MySQL Server (local or remote)
- Create a database user with privileges

## 2) Create the DB and Tables
```sql
CREATE DATABASE traffic_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE traffic_db;
-- Then run the file below:
-- sql/schema.sql
```
Run the statements inside `sql/schema.sql` to create tables and seed sample data.

## 3) Configure Environment
Copy `.env.example` to `.env` and edit:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=traffic_db
DB_PORT=3306
FLASK_DEBUG=True
SECRET_KEY=dev-secret-key-change-me
```

## 4) Install & Run
```bash
pip install -r requirements.txt
# Load env vars (Linux/Mac):
export $(grep -v '^#' .env | xargs)
# Windows: set them in PowerShell or use a .env loader
python run.py
# Open http://localhost:5000
```

## 5) Features
- Manage Drivers, Vehicles, Officers, Violations
- Issue Challans
- Analysis queries:
  - Unpaid challans
  - Violations by driver name
  - Challans per officer
  - Total fine collected (paid only) by violation type
  - Challans between two dates
  - Vehicles with >1 violation
  - Vehicles registered by drivers in a city (e.g., Delhi)

## 6) Notes
- Lightweight forms (no WTForms)
- Uses MySQL connection pool
- Edit UI in `app/templates/`
- Seed data inside `sql/schema.sql`
# Trafic-Management-System
