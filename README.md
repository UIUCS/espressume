# ☕ Espressume

Shots of unfiltered career & course advice from UIUC upperclassmen (Juniors & Seniors) for incoming students in 4–5 person virtual coffee chats over Zoom.

---

## 🚀 Quick Start

### 1. Set Up Environment
```bash
# Clone or navigate to the directory
git clone https://github.com/UIUCS/espressume.git
cd espressume

# Create & activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Seed Database
```bash
python seed_data.py
```
This populates realistic UIUC upperclassmen mentor profiles (Google SWE, Citadel Quant, Apple Hardware, Bain Consulting, Meta SWE, NVIDIA Systems, NCSA AI Lab, Carle Pre-Med) and sample table bookings.

### 3. Run the App
```bash
python app.py
```
Open **[http://127.0.0.1:5001](http://127.0.0.1:5001)** in your browser.

---

## 🧭 Routes & Features

| Route | Description |
|---|---|
| `/` | **The Menu:** Master directory with major/college dropdowns, roast level filters (Medium/Dark Roast), and dot leader menu board. |
| `/mentors/<id>` | **Table Details:** Full bio, career journey, discussion topics, and integrated Calendly scheduling widget. |
| `/book/<id>` | **Pull up a chair:** Captures student name, `@illinois.edu` email, and discussion questions before Calendly reservation. |
| `/my-sessions` | **Your Tab:** Zero-password magic lookup, loyalty punch card, and table history with "Refill" rebooking. |
| `/admin` | **Flask-Admin Portal:** Full CRUD dashboard to add/edit mentors, view bookings, and export leads. |
| `/api/mentors` | **REST API:** JSON endpoint of all active mentors. |

---

## 💡 Key Product Mechanics

1. **4–5 Person Group Coffee Chats:**
   - **Cost for Underclassmen:** ~$10/seat (affordable impulse buy, low friction).
   - **Incentive for Upperclassmen:** ~$40–$50 per 45-minute session.
   - **Group Dynamics:** Peer questions keep conversations natural without 1-on-1 pressure.
2. **Table Numbers & Roasts:**
   - Mentors and bookings are organized by Table (`Table 01`, `Table 04`) and Blend (`Medium Roast` for Juniors, `Dark Roast` for Seniors/Alumni).
3. **10-Chat Loyalty Punch Card:**
   - Tracks chat history with coffee ring stamps on Your Tab.

---

## 🧪 Running Tests

```bash
pytest test_app.py -v
```

---

## ☁️ Deployment (Render / Railway / Cloud Run)

- **Start Command:** `gunicorn app:app`
- **Python Version:** 3.10+
- **Environment Variables:**
  - `SECRET_KEY`: Set to a strong random key in production.
  - `DATABASE_URL`: Defaults to SQLite `illini_chats.db`. Can point to PostgreSQL if scaling up.
