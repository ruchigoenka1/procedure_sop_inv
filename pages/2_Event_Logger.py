# pages/2_Event_Logger.py
from datetime import date
import pandas as pd
import streamlit as st
from state import init_state
from engine import get_next_stages

st.set_page_config(page_title="Dynamic Event Logger", layout="wide")
init_state()

st.title("2. Dynamic Event Logger")

phase = st.radio("Select Phase", ["INQUIRY", "SO_DISPATCH"], horizontal=True)
phase_stages = [s for s in st.session_state.sop_config if s["phase"] == phase]
stage_by_name = {s["stage_name"]: s for s in phase_stages}

# --- Enforce Valid Next Steps Based on Latest Logged Event ---
record_id_label = "Inquiry_ID" if phase == "INQUIRY" else "PO_Number"
existing_df = st.session_state.inq_log if phase == "INQUIRY" else st.session_state.so_log
id_col = "inquiry_id" if phase == "INQUIRY" else "po_number"

record_id = st.text_input(f"Enter {record_id_label} (new or existing)")
allowed_stages = phase_stages

if record_id and id_col in existing_df.columns:
    matches = existing_df[existing_df[id_col].astype(str) == record_id.strip()]
    if not matches.empty:
        last_status = matches.iloc[-1]["event_status"]
        curr_stage = stage_by_name.get(last_status)
        if curr_stage:
            next_list = get_next_stages(st.session_state.sop_config, curr_stage["stage_id"])
            if next_list:
                allowed_stages = next_list
                st.info(f"Current status: **{last_status}** → Showing only valid next steps from your SOP.")
            else:
                st.warning(f"Current status: **{last_status}** is a terminal stage (no further transitions defined).")
                allowed_stages = []

if allowed_stages:
    selected_stage_name = st.selectbox("Select Event Stage", [s["stage_name"] for s in allowed_stages])
    stage_rule = stage_by_name[selected_stage_name]

    with st.form("dynamic_event_form"):
        c1, c2 = st.columns(2)
        payload = {"log_date": date.today(), "event_status": selected_stage_name, "custom_data": {}}

        with c1:
            if phase == "INQUIRY":
                payload["inquiry_id"] = record_id
                payload["customer_name"] = st.text_input("Customer_Name")
                payload["sku_code"] = st.text_input("SKU_Code")
                payload["inquired_qty"] = st.number_input("Inquired_Qty", min_value=0, step=1)
                if "converted_po_number" in stage_rule.get("required_fields", []):
                    payload["converted_po_number"] = st.text_input("Converted_PO_Number *")
            else:
                payload["inquiry_id"] = st.text_input("Inquiry_ID (optional)")
                payload["po_number"] = record_id
                payload["sku_code"] = st.text_input("SKU_Code *")
                payload["lot_id"] = st.number_input("Lot_ID *", min_value=1, value=1, step=1)
                payload["order_qty"] = st.number_input("Order_Qty", min_value=0, step=1)
                payload["dispatched_qty"] = st.number_input("Dispatched_Qty", min_value=0, step=1)
                payload["cancelled_qty"] = st.number_input("Cancelled_Qty", min_value=0, step=1)
                if "invoice_number" in stage_rule.get("required_fields", []):
                    payload["invoice_number"] = st.text_input("Invoice_Number *")

        with c2:
            payload["reason_notes"] = st.text_area("Reason / Notes")
            for cf in stage_rule.get("custom_fields", []):
                payload["custom_data"][cf] = st.text_input(f"{cf.replace('_', ' ').title()} (Custom SOP Field)")

        if st.form_submit_button("Log Immutable Event", type="primary"):
            target_key = "inq_log" if phase == "INQUIRY" else "so_log"
            st.session_state[target_key] = pd.concat(
                [st.session_state[target_key], pd.DataFrame([payload])], ignore_index=True
            )
            st.success(f"Logged `{selected_stage_name}` for `{record_id}`!")
