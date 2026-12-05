# 💊 Near-Expiry Medication Tracker

A small, focused Streamlit app that helps track medication lots by expiry date.

**Why this exists**  
In real pharmacy work, near-expiry stock is a constant operational and patient-safety concern.  
This project practices the exact domain logic needed later (date calculations, lot tracking, visual alerts) while staying deliberately small.

---

## Features

- Add a medication lot (name or DIN, lot number, expiry date, quantity)
- Clean list of all active lots
- Automatically calculates **days until expiry**
- Sorts by soonest expiry first
- Colour-coded status:
  - 🔴 Red → expires in ≤ 30 days
  - 🟡 Yellow → 31–90 days
  - 🟢 Green → more than 90 days
- Search / filter by medication name
- Mark a lot as “used up” or permanently delete it
- Simple CSV storage (persists between sessions)

No full dispensing workflow, no user roles, no complex ordering — just the core near-expiry problem.

---

## Live Demo

> Once deployed on Streamlit Community Cloud, paste the public URL here.

---

## Screenshots

*(Add 2–3 screenshots after you run the app locally)*

- Overview with colour metrics
- Adding a new lot
- Filtered / sorted list with actions

---

## Tech Stack

- **Python 3.10+**
- **Streamlit** – rapid web UI
- **Pandas** – data handling
- **CSV** – simple persistent storage

---

## Local Setup

### 1. Clone the repo

```bash
git clone https://github.com/namrataurankar/near-expiry-medication-tracker.git
cd near-expiry-medication-tracker
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## Deploy for free (public link)

1. Push this repo to GitHub (already done if you cloned from the link above).
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Select this repository → `app.py` as the main file
5. Deploy

You will get a public URL you can put in the “Live Demo” section above and on your resume/portfolio.

---

## Project Structure

```
near-expiry-medication-tracker/
├── app.py              # Main Streamlit application
├── requirements.txt    # Dependencies
├── medications.csv     # Auto-created data file (gitignored)
├── .gitignore
└── README.md
```

---

## Next Steps (Natural Extensions)

Once this feels solid:

1. Add “Will this fill go past expiry?” check when entering a quantity to dispense
2. Simple email / Slack alert for lots entering the red zone
3. Export report of near-expiry items
4. Basic multi-user support

These build directly on the date and lot logic you already have.

---

## Inspiration

This project comes from real pharmacy inventory pain points:  
expired stock is waste, near-expiry stock creates operational pressure, and visual prioritisation helps staff act early.

---

Built with ❤️ as a first portfolio project.
