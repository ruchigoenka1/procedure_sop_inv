# pages/3_Dashboard.py
import streamlit as st
from state import init_state
from analytics import build_master_view

st.set_page_config(page_title="Master & Fill Rate Dashboard", layout="wide")
init_state()

st.title("3. Auto-Generated Master & Fill Rate Summary")

master_df = build_master_view(
    st.session_state.inq_log,
    st.session_state.so_log,
    st.session_state.sop_config,
)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Open Backlog (Units)", f"{master_df['open_balance_qty'].sum():,.0f}")
k2.metric("Avg Gross Fill Rate", f"{master_df['gross_fill_pct'].mean():.1f}%")
k3.metric("Avg Net Fill Rate", f"{master_df['net_fill_pct'].mean():.1f}%")
k4.metric("Active Order Lots", f"{len(master_df)}")

with st.expander("View Auto-Generated Master Table", expanded=True):
    st.dataframe(master_df, use_container_width=True)
