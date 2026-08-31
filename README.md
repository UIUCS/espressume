# Espressume

Small-group coffee chats connecting UIUC underclassmen with juniors and seniors for course advice, recruiting playbooks, and resume critiques.

---

## Quick Start

```bash
# Clone repository
git clone https://github.com/UIUCS/espressume.git
cd espressume

# Create virtualenv and install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Seed database
python seed_data.py

# Run local server
python app.py
```

Server runs at `http://127.0.0.1:5001`.

---

## Architecture & Routes

- `/` — Mentor roster with major and roast (experience level) filters.
- `/mentors/<id>` — Mentor profile and embedded Calendly scheduler.
- `/book/<id>` — Email and question intake before scheduling.
- `/my-sessions` — Lookup table history and 10-chat punch card by Illinois email.
- `/admin` — Flask-Admin database dashboard for mentors, bookings, and waitlist leads.
- `/api/mentors` — JSON endpoint returning active mentors.

---

## Design System

- **Palette:** Near-black (`#1C1917`), cream (`#FAF7F2`), and muted terracotta (`#B85333`).
- **Typography:** Fraunces (serif display) and Inter (sans body).
- **Structure:** Printed menu board with dot leaders, table numbers (`Table 01`), and loyalty punch card mechanics.

---

## Testing

```bash
pytest test_app.py -v
```
