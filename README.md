# 💊 Near-Expiry Medication Tracker

A small Streamlit app that tracks medication lots by expiry date, with DIN-based identification, colour-coded alerts, and fridge-storage support.

## About This Prototype

This repository is a simplified public prototype inspired by real-world healthcare inventory and expiry-tracking challenges in the healthcare sector. It is a small, standalone version of a broader concept that is kept private for confidentiality, and I would be glad to discuss that larger idea with interested healthcare IT teams.

The prototype focuses on the core near-expiry problem: recording medication lots, calculating days until expiry, and making urgent items easy to spot. It does not include a full dispensing workflow, user roles, or ordering.

## Development Notes

I built this project while learning Python and Streamlit from scratch, and I used AI tools as a learning and development aid along the way.

## Features

- Add a medication lot with medication name, DIN, lot number, expiry date, quantity, unit, and storage location
- Require medication name, DIN, and lot number before a lot can be added
- Record storage as room temperature or refrigerator, and mark fridge items with a snowflake icon
- Overview metrics calculated from all active lots: active lots, critical (≤ 30 days), watch (31–90 days), and fridge items
- Automatically calculate **days until expiry** and sort lots by soonest expiry first
- Colour-coded status:
  - 🔴 Red — expires in ≤ 30 days
  - 🟡 Yellow — 31–90 days
  - 🟢 Green — more than 90 days
- Search by medication name or DIN
- Filter to fridge items only
- Optionally show lots that have been marked used up
- Mark a lot as used up, or permanently delete it
- Store data in a CSV file so entries persist between sessions

## Tech Stack

- **Python 3.10+**
- **Streamlit** — web interface
- **Pandas** — data handling
- **CSV** — simple persistent storage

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

### 4. Optional: load the sample data

To preview the app with sample lots, copy the included sample file to `medications.csv` before starting the app:

```bash
# Windows
copy sample_medications.csv medications.csv

# macOS / Linux
cp sample_medications.csv medications.csv
```

If you skip this step, the app creates an empty `medications.csv` the first time it runs. `medications.csv` is gitignored, so local entries are not committed.

### 5. Run the app

```bash
streamlit run app.py
```

The app opens in your browser at `http://localhost:8501`.

## Screenshots

Screenshots are stored separately in the [`screenshots/`](screenshots/) folder:

- [Dashboard overview](screenshots/dashboard-overview.png)
- [Add new lot](screenshots/add-new-lot.png)
- [DIN search](screenshots/din-search.png)
- [Sidebar legend](screenshots/sidebar-legend.png)

## Project Structure

```
near-expiry-medication-tracker/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Dependencies
├── sample_medications.csv    # Sample lots for previewing the app
├── medications.csv           # Runtime data file (created locally, gitignored)
├── screenshots/              # App screenshots
│   ├── dashboard-overview.png
│   ├── add-new-lot.png
│   ├── din-search.png
│   └── sidebar-legend.png
├── .gitignore
└── README.md
```

## Next Steps

Possible extensions that build on the existing date and lot logic:

1. Add a check for whether a planned supply would go past the expiry date
2. Add a simple email or Slack alert when lots enter the red zone
3. Export a report of near-expiry items
4. Add basic multi-user support

---

Built as a healthcare IT portfolio project.
