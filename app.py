import streamlit as st
import pandas as pd
from datetime import datetime, date
import os

# ============================================================
# Near-Expiry Medication Tracker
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
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE, dtype={"din": str, "lot_number": str})
        if not df.empty:
            df["expiry_date"] = pd.to_datetime(df["expiry_date"]).dt.date
            df["din"] = df["din"].fillna("")
            df["lot_number"] = df["lot_number"].fillna("")
        return df
    else:
        df = pd.DataFrame(columns=[
            "id", "name", "din", "lot_number", "expiry_date",
            "quantity", "unit", "storage", "status"
        ])
        df.to_csv(DATA_FILE, index=False)
        return df

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

def calculate_days_until_expiry(expiry):
    today = date.today()
    if isinstance(expiry, str):
        expiry = datetime.strptime(expiry, "%Y-%m-%d").date()
    return (expiry - today).days

def get_status_emoji(days):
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
st.caption("DIN-based lot tracking • Colour-coded expiry alerts • Fridge items supported")

df = load_data()

# ==================== SIDEBAR: Add new lot ====================
with st.sidebar:
    st.header("➕ Add New Lot")

    with st.form("add_lot_form", clear_on_submit=True):
        name = st.text_input("Medication Name *", placeholder="e.g. Teva-Lenoltec No.3 300/15/30")
        din = st.text_input("DIN *", placeholder="e.g. 02241234")
        lot_number = st.text_input("Lot Number *", placeholder="e.g. LOT-A29B")
        expiry_date = st.date_input("Expiry Date *", min_value=date.today())

        col_q, col_u = st.columns(2)
        with col_q:
            quantity = st.number_input("Quantity *", min_value=1, value=1, step=1)
        with col_u:
            unit = st.selectbox("Unit *", ["tablets", "puffers", "bottles", "ml", "units", "boxes", "other"])

        storage = st.radio("Storage *", ["Room Temperature", "Refrigerator"], horizontal=True)

        submitted = st.form_submit_button("Add Lot", type="primary", use_container_width=True)

        if submitted:
            if not name or not din or not lot_number:
                st.error("Please fill in Medication Name, DIN and Lot Number.")
            else:
                new_id = 1 if df.empty else int(df["id"].max()) + 1

                new_row = {
                    "id": new_id,
                    "name": name.strip(),
                    "din": din.strip(),
                    "lot_number": lot_number.strip(),
                    "expiry_date": expiry_date,
                    "quantity": quantity,
                    "unit": unit,
                    "storage": storage,
                    "status": "active"
                }

                df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                save_data(df)
                st.success(f"Added: {name} (DIN {din})")
                st.rerun()

    st.divider()
    st.markdown("### Legend")
    st.markdown("🔴 **Red** — ≤ 30 days")
    st.markdown("🟡 **Yellow** — 31–90 days")
    st.markdown("🟢 **Green** — > 90 days")
    st.markdown("❄️ = Refrigerator item")

# ==================== MAIN AREA ====================

# Overview metrics (always calculated from all active lots)
active_df = df[df["status"] == "active"].copy() if not df.empty else df.copy()
if not active_df.empty:
    active_df["days_until_expiry"] = active_df["expiry_date"].apply(calculate_days_until_expiry)

st.subheader("Overview")
m1, m2, m3, m4 = st.columns(4)

total_active = len(active_df)
red_count = len(active_df[active_df["days_until_expiry"] <= 30]) if not active_df.empty else 0
yellow_count = len(active_df[(active_df["days_until_expiry"] > 30) & (active_df["days_until_expiry"] <= 90)]) if not active_df.empty else 0
fridge_count = len(active_df[active_df["storage"] == "Refrigerator"]) if not active_df.empty else 0

m1.metric("Active Lots", total_active)
m2.metric("🔴 Critical (≤30d)", red_count)
m3.metric("🟡 Watch (31–90d)", yellow_count)
m4.metric("❄️ Fridge Items", fridge_count)

st.divider()

# Search & Filters
col1, col2, col3 = st.columns([3, 1, 1])
with col1:
    search_term = st.text_input("🔍 Search by name or DIN", placeholder="Type name or DIN...")
with col2:
    show_fridge_only = st.checkbox("Show Fridge only", value=False)
with col3:
    show_used = st.checkbox("Show used-up", value=False)

# Filter display data
if show_used:
    display_df = df.copy()
else:
    display_df = df[df["status"] == "active"].copy() if not df.empty else df.copy()

if show_fridge_only and not display_df.empty:
    display_df = display_df[display_df["storage"] == "Refrigerator"]

if search_term and not display_df.empty:
    display_df = display_df[
        display_df["name"].str.contains(search_term, case=False, na=False) |
        display_df["din"].astype(str).str.contains(search_term, case=False, na=False)
    ]

# Calculate + sort + display
if not display_df.empty:
    display_df["days_until_expiry"] = display_df["expiry_date"].apply(calculate_days_until_expiry)
    display_df = display_df.sort_values("days_until_expiry")

    st.subheader("Medication Lots")

    for idx, row in display_df.iterrows():
        days = row["days_until_expiry"]
        colour = get_status_emoji(days)
        fridge_icon = "❄️ " if row["storage"] == "Refrigerator" else ""

        with st.container():
            c1, c2, c3, c4, c5 = st.columns([3.5, 1.8, 1.8, 1.5, 2])

            with c1:
                st.markdown(f"**{colour} {fridge_icon}{row['name']}**")
                st.caption(f"DIN: `{row['din']}`  •  Lot: `{row['lot_number']}`")

            with c2:
                st.write("**Expiry**")
                st.write(row["expiry_date"].strftime("%Y-%m-%d") if hasattr(row["expiry_date"], "strftime") else row["expiry_date"])

            with c3:
                st.write("**Days left**")
                if days < 0:
                    st.markdown(f":red[**Expired ({abs(days)}d ago)**]")
                else:
                    st.write(f"**{days}** days")

            with c4:
                st.write("**Qty**")
                st.write(f"{int(row['quantity'])} {row['unit']}")

            with c5:
                st.write("")
                btn_col1, btn_col2 = st.columns(2)

                if row["status"] == "active":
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

elif df.empty:
    st.info("No medication lots yet. Use the sidebar to add your first one.")
else:
    st.info("No medication lots match your current search or filter.")

st.markdown("---")
st.caption("DIN-based • Fridge support • Built for healthcare inventory workflows")
