# state.py
import pandas as pd
import streamlit as st
from engine import DEFAULT_SOP

DATA_PATH = "data/Order_Activity_Log_Prototype-v7.xlsx"

def init_state():
    if "sop_config" not in st.session_state:
        st.session_state.sop_config = DEFAULT_SOP.copy()

    if "inq_log" not in st.session_state:
        df_inq = pd.read_excel(DATA_PATH, sheet_name="Inquiry_Input_Log", header=2)
        df_inq.columns = [c.strip().lower() for c in df_inq.columns]
        df_inq["custom_data"] = [{} for _ in range(len(df_inq))]
        st.session_state.inq_log = df_inq

    if "so_log" not in st.session_state:
        df_so = pd.read_excel(DATA_PATH, sheet_name="SO_Dispatch_Input_Log", header=2)
        df_so.columns = [c.strip().lower() for c in df_so.columns]
        df_so["custom_data"] = [{} for _ in range(len(df_so))]
        st.session_state.so_log = df_so
