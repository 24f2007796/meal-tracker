# Thali Tracker

A calorie & macro tracker built for Indian home food (rice, roti, dal, sabzi, curries)
alongside Western items (pasta, sandwiches, salads, etc.) — with gram-level precision
for composite dishes, e.g. logging exactly how much chicken you ate inside a chicken curry.

**Stack:** Vue 3 + Vite (frontend) · Flask + SQLAlchemy (backend) · SQLite (database)

---

## 1. Prerequisites

- **Python 3.9+** — check with `python3 --version`
- **Node.js 18+** — check with `node --version`. Get it from [nodejs.org](https://nodejs.org) if missing.

---

## 2. Backend setup (Flask + SQLite)

Open a terminal:

```bash
cd calorie-tracker/backend
python3 -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python3 app.py
```

This starts the API at **http://127.0.0.1:5000**.
On first run it automatically creates `calorie_tracker.db` and seeds it with 144
food items (Indian + Western). Leave this terminal running.

---

## 3. Frontend setup (Vue + Vite)

Open a **second** terminal:

```bash
cd calorie-tracker/frontend
npm install
npm run dev
```

This starts the app at **http://localhost:5173** — open that in your browser.
The Vite dev server proxies `/api/*` calls to the Flask backend automatically
(see `vite.config.js`), so both need to be running at the same time.

---

## 4. Using the app

- **Today** — your dashboard: a "thali" ring showing calories eaten vs goal, with
  protein/carbs/fat as three compartments, plus today's meal-wise log.
- **Add** — search the food database, pick a meal (Breakfast/Lunch/Snacks/Dinner),
  choose a household unit (katori, roti, piece, cup...) or enter custom grams.
  For dishes like chicken curry, egg curry, paneer sabzi, etc. you'll also see a
  field to enter the exact weight of the main ingredient (chicken, egg, paneer) —
  the app calculates its macros separately from the gravy/base.
  You can also add your own custom foods here.
- **Diary** — see, edit, or delete anything you've logged for a day. Use the
  ‹ › arrows on the dashboard to look at past days.
- **Trends** — 7/30-day calorie chart and your most frequently logged foods.
- **Profile** — enter age/weight/height/activity level for an auto-calculated
  calorie and macro target (Mifflin-St Jeor formula), or turn off auto-calculate
  and set your own targets.

All data is stored in `backend/calorie_tracker.db` — it persists across restarts.
To back it up, just copy that file. To start fresh, stop the server, delete the
file, and restart `app.py` (it will reseed the food database automatically).

---

## 5. Project structure

```
calorie-tracker/
├── backend/
│   ├── app.py            # Flask routes + nutrition calculation logic
│   ├── models.py         # SQLAlchemy models (Food, DiaryEntry, Profile)
│   ├── seed_data.py       # Initial food database (144 items)
│   ├── requirements.txt
│   └── calorie_tracker.db  # created on first run
└── frontend/
    ├── src/
    │   ├── App.vue        # tab navigation + shared state
    │   ├── api.js          # fetch wrapper for the Flask API
    │   ├── style.css       # design tokens (colors, fonts)
    │   └── components/
    │       ├── ThaliRing.vue   # dashboard's signature visual
    │       ├── Dashboard.vue
    │       ├── AddFood.vue
    │       ├── Diary.vue
    │       ├── Trends.vue
    │       └── Profile.vue
    ├── vite.config.js     # dev server + API proxy config
    └── package.json
```

## 6. Adding more foods later

Foods live in the SQLite database, not just `seed_data.py`. You can add new ones
anytime from the **Add** tab ("+ Add your own food") without touching code — they're
saved permanently. If you want to bulk-edit the built-in database, edit
`backend/seed_data.py` and delete `calorie_tracker.db` to reseed (this wipes your
diary history too, so back up the .db file first if you've been logging for a while).
