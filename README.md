# IIM Lucknow Visitor Management System

Campus-native visitor management platform built from the IIM Lucknow VMS PRD (MVP).

## Features (MVP)

- **Host portal** — create visitor invitations, approve/reject guests
- **Visitor registration** — public invite link, Aadhaar consent, hashed ID storage
- **QR gate passes** — signed JWT embedded in QR codes
- **Guard app** — camera QR scan, manual verify, entry/exit, emergency logging
- **Warden dashboard** — approve overnight/hostel guest requests
- **CSO/Admin dashboard** — live occupancy, audit log, watchlist, campus lockdown
- **Offline bundle** — sync approved passes to localStorage for gate backup
- **Audit trail** — immutable action log for compliance

## Tech Stack

- Python 3.10+, FastAPI, SQLAlchemy, SQLite
- Jinja2 templates + Tailwind CSS
- JWT (python-jose) for sessions and QR passes
- html5-qrcode for guard camera scanning

## Quick Start

```bash
cd "/Users/susanthlavudya/Documents/IIML/Term 4/APPM/VMS"

# Create virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Seed database with demo data
python seed.py

# Start server
python run.py
```

Open **http://localhost:8000**

## Demo Accounts

| Role | Email | Password |
|------|-------|----------|
| Student Host | student@iiml.ac.in | student123 |
| Faculty Host | faculty@iiml.ac.in | faculty123 |
| Warden | warden@iiml.ac.in | warden123 |
| Guard | guard@iiml.ac.in | guard123 |
| CSO | cso@iiml.ac.in | cso123 |
| Admin | admin@iiml.ac.in | admin123 |
| Placement | placement@iiml.ac.in | placement123 |

## End-to-End Demo Flow

1. Login as **student@iiml.ac.in**
2. Create invitation for a parent visit (select Hostel zone)
3. Copy the registration link shown after creation
4. Open link in incognito → complete Aadhaar + consent
5. Login as **warden@iiml.ac.in** → approve if overnight, else approve as host
6. View gate pass QR at `/pass/{token}`
7. Login as **guard@iiml.ac.in** → paste QR token in manual field (or scan) → Entry
8. Switch direction to Exit → scan again
9. Login as **cso@iiml.ac.in** → view dashboard, audit log, lockdown

## Project Structure

```
VMS/
├── app/
│   ├── main.py          # FastAPI routes
│   ├── models.py        # SQLAlchemy models
│   ├── services.py      # Business logic
│   ├── auth_utils.py    # Auth, QR, hashing
│   └── config.py
├── templates/           # Jinja2 HTML
├── static/              # CSS, JS
├── seed.py              # Demo data
├── run.py               # Dev server
├── requirements.txt
└── PRD-IIML-Visitor-Management-System.md
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/scan` | Gate scan (guard) |
| POST | `/api/guard/emergency` | Log emergency |
| GET | `/api/guard/offline-bundle` | Offline pass sync |
| POST | `/api/guard/override` | Request CSO override |

## Security Notes (Development)

- Change `SECRET_KEY` in production via `.env`
- SQLite is for development; use PostgreSQL in production
- Camera access requires HTTPS in production (localhost OK for dev)

## PRD Reference

See `PRD-IIML-Visitor-Management-System.md` for full product specification.
