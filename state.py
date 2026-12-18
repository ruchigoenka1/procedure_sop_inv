# state.py
from pathlib import Path
import pandas as pd
import streamlit as st
from engine import DEFAULT_SOP

BASE_DIR = Path(__file__).resolve().parent
CANDIDATE_PATHS = [
    BASE_DIR / "data" / "Order_Activity_Log_Prototype-v7.xlsx",
    BASE_DIR / "Order_Activity_Log_Prototype-v7.xlsx",
]

def _find_data_path():
    for path in CANDIDATE_PATHS:
        if path.exists():
            return path
    return None

def init_state():
    if "sop_config" not in st.session_state:
        st.session_state.sop_config = DEFAULT_SOP.copy()

    if "inq_log" not in st.session_state or "so_log" not in st.session_state:
        data_path = _find_data_path()

        if data_path is not None:
            df_inq = pd.read_excel(data_path, sheet_name="Inquiry_Input_Log", header=2)
            df_inq.columns = [c.strip().lower() for c in df_inq.columns]
            df_inq["custom_data"] = [{} for _ in range(len(df_inq))]

            df_so = pd.read_excel(data_path, sheet_name="SO_Dispatch_Input_Log", header=2)
            df_so.columns = [c.strip().lower() for c in df_so.columns]
            df_so["custom_data"] = [{} for _ in range(len(df_so))]
        else:
            # Fallback if the Excel file isn't pushed to GitHub yet
            df_inq = pd.DataFrame(columns=[
                "log_date", "inquiry_id", "inquiry_date", "customer_name",
                "sku_code", "inquired_qty", "customer_req_date",
                "event_status", "converted_po_number", "reason_notes", "custom_data"
            ])
            df_so = pd.DataFrame(columns=[
                "log_date", "inquiry_id", "po_number", "po_date", "customer_name",
                "sku_code", "lot_id", "order_qty", "dispatched_qty", "cancelled_qty",
                "invoice_number", "event_status", "target_delivery_date", "reason_notes", "custom_data"
            ])
            st.warning(
                "Seed file `Order_Activity_Log_Prototype-v7.xlsx` not found. "
                "Starting with empty logs (or upload it in the repo under `data/`)."
            )

        st.session_state.inq_log = df_inq
        st.session_state.so_log = df_so
