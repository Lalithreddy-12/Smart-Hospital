# Smart Hospital Queue, Bed, and Admission - Prototype

This is a minimal, runnable prototype implementing core concepts from the provided project PDFs:
- OPD queuing (token generation & simple priority)
- Real-time bed availability tracking (SQLite-backed)
- Digital admission form (basic)
- City-wide integration endpoint (JSON API)

The prototype is intentionally small so you can run it locally and extend it.

## Requirements
- Python 3.8+
- Virtualenv recommended

## Setup (Linux / macOS / Windows PowerShell)
1. Create & activate virtualenv:
   ```bash
   python -m venv .venv
   # Linux / macOS
   source .venv/bin/activate
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Initialize database with sample data:
   ```bash
   python init_db.py
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

## Features included
- Hospital list + bed status page
- Book OPD token (basic priority: emergency >
  regular)
- Admin dashboard to view tokens and beds
- Simple JSON API suitable for "city-wide integration"

## Extending the prototype
- Replace SQLite with PostgreSQL / MySQL
- Add auth (Firebase / OAuth / Aadhaar flow placeholder)
- Add WebSockets or Firebase for real-time updates
- Integrate IoT bed sensors by pushing to `/api/bed_update`

