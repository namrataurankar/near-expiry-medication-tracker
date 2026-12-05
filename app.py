import streamlit as st
import pandas as pd
from datetime import datetime, date
import os

# ============================================================
# Near-Expiry Medication Tracker
# A simple Streamlit app for tracking medication lots by expiry
# ============================================================

st.set_page_config(
    page_title="Near-Expiry Medication Tracker",
    page_icon="💊",
    layout="wide"
)

DATA_FILE = "medications.csv"

# ------------------------------------------------------------
# Helper functions
# ------------------------------------------------------------

def load_data():
    """Load medication data from CSV. Create empty file if missing."""
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        # Ensure expiry is treated as date
        if not df.empty:
            df["expiry_date"] = pd.to_datetime(df["expiry_date"]).dt.date
        return df
    else:
        # Create empty dataframe with correct columns
        df = pd.DataFrame(columns=[
            "id", "name", "lot_number", "expiry_date", "quantity", "status"
        ])
        df.to_csv(DATA_FILE, index=False)
        return df


def save_data(df):
    """Save dataframe back to CSV."""
    df.to_csv(DATA_FILE, index=False)


def calculate_days_until_expiry(expiry):
    """Return number of days from today until expiry (can be negative)."""
    today = date.today()
    if isinstance(expiry, str):
        expiry = datetime.strptime(expiry, "%Y-%m-%d").date()
    return (expiry - today).days


def get_colour(days):
    """Return colour label based on days until expiry."""
    if days <= 30:
        return "🔴 Red (≤ 30 days)"
    elif days <= 90:
        return "🟡 Yellow (31–90 days)"
    else:
        return "🟢 Green (> 90 days)"


def get_status_emoji(days):
    """Simple emoji for the table."""
    if days <= 30:
        return "🔴"
    elif days <= 90:
        return "🟡"
    else:
        return "🟢"


# ------------------------------------------------------------
# App UI
# ------------------------------------------------------------

st.title("💊 Near-Expiry Medication Tracker")
st.caption("Track medication lots by expiry date • Colour-coded alerts • Simple & practical")

# Load data
df = load_data()

# Only keep active lots by default
if not df.empty:
    active_df = df[df["status"] == "active"].copy()
else:
    active_df = df.copy()

# ==================== SIDEBAR: Add new lot ====================
with st.sidebar:
    st.header("➕ Add New Lot")

    with st.form("add_lot_form", clear_on_submit=True):
        name = st.text_input("Medication Name or DIN *", placeholder="e.g. Amoxicillin 500mg or 02212345")
        lot_number = st.text_input("Lot Number *", placeholder="e.g. LOT-2024-A12")
        expiry_date = st.date_input("Expiry Date *", min_value=date.today())
        quantity = st.number_input("Quantity *", min_value=1, value=1, step=1)

        submitted = st.form_submit_button("Add Lot", type="primary", use_container_width=True)

        if submitted:
            if not name or not lot_number:
                st.error("Please fill in Medication Name and Lot Number.")
            else:
                # Generate simple incremental ID
                new_id = 1 if df.empty else int(df["id"].max()) + 1

                new_row = {
                    "id": new_id,
                    "name": name.strip(),
                    "lot_number": lot_number.strip(),
                    "expiry_date": expiry_date,
                    "quantity": quantity,
                    "status": "active"
                }

                df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                save_data(df)
                st.success(f"Added: {name} (Lot {lot_number})")
                st.rerun()

    st.divider()
    st.markdown("### Legend")
    st.markdown("🔴 **Red** — expires in ≤ 30 days")
    st.markdown("🟡 **Yellow** — 31–90 days")
    st.markdown("🟢 **Green** — more than 90 days")

# ==================== MAIN AREA ====================

# Search / Filter
col1, col2 = st.columns([3, 1])
with col1:
    search_term = st.text_input("🔍 Search by medication name", placeholder="Type part of the name...")
with col2:
    show_used = st.checkbox("Show used-up lots", value=False)

# Prepare display dataframe
if show_used:
    display_df = df.copy()
else:
    display_df = df[df["status"] == "active"].copy() if not df.empty else df.copy()

if search_term and not display_df.empty:
    display_df = display_df[
        display_df["name"].str.contains(search_term, case=False, na=False)
    ]

# Calculate days until expiry and sort
if not display_df.empty:
    display_df["days_until_expiry"] = display_df["expiry_date"].apply(calculate_days_until_expiry)
    display_df = display_df.sort_values("days_until_expiry")  # soonest first

    # Summary metrics
    st.subheader("Overview")
    m1, m2, m3, m4 = st.columns(4)

    total_active = len(df[df["status"] == "active"]) if not df.empty else 0
    red_count = len(display_df[display_df["days_until_expiry"] <= 30])
    yellow_count = len(display_df[(display_df["days_until_expiry"] > 30) & (display_df["days_until_expiry"] <= 90)])
    green_count = len(display_df[display_df["days_until_expiry"] > 90])

    m1.metric("Active Lots", total_active)
    m2.metric("🔴 Critical (≤30d)", red_count)
    m3.metric("🟡 Watch (31–90d)", yellow_count)
    m4.metric("🟢 Safe (>90d)", green_count)

    st.divider()

    st.subheader("Medication Lots")

    # Display each lot as a clean card-like row
    for idx, row in display_df.iterrows():
        days = row["days_until_expiry"]
        colour = get_status_emoji(days)
        status_label = row["status"]

        # Card container
        with st.container():
            c1, c2, c3, c4, c5 = st.columns([3, 2, 2, 1.5, 2])

            with c1:
                st.markdown(f"**{colour} {row['name']}**")
                st.caption(f"Lot: `{row['lot_number']}`")

            with c2:
                st.write(f"**Expiry**")
                st.write(row["expiry_date"].strftime("%Y-%m-%d") if hasattr(row["expiry_date"], "strftime") else row["expiry_date"])

            with c3:
                st.write(f"**Days left**")
                if days < 0:
                    st.markdown(f":red[**Expired ({abs(days)}d ago)**]")
                else:
                    st.write(f"**{days}** days")

            with c4:
                st.write(f"**Qty**")
                st.write(int(row["quantity"]))

            with c5:
                st.write("")  # spacing
                btn_col1, btn_col2 = st.columns(2)

                if status_label == "active":
                    if btn_col1.button("Used up", key=f"used_{row['id']}", use_container_width=True):
                        df.loc[df["id"] == row["id"], "status"] = "used"
                        save_data(df)
                        st.rerun()
                else:
                    st.caption("Used up")

                if btn_col2.button("Delete", key=f"del_{row['id']}", use_container_width=True):
                    df = df[df["id"] != row["id"]]
                    save_data(df)
                    st.rerun()

            st.divider()

else:
    st.info("No medication lots yet. Use the sidebar to add your first one.")

# Footer
st.markdown("---")
st.caption("Built as a portfolio project inspired by real pharmacy inventory challenges • Near-expiry awareness helps reduce waste and improve patient safety.")
