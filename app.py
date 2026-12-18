# app.py
import streamlit as st
from state import init_state

st.set_page_config(page_title="Dynamic SOP Workflow App", layout="wide")
init_state()

st.title("Dynamic Enquiry-to-Dispatch Workflow")
st.write(
    "Define your own SOP in **1. SOP Builder**, and the **Event Logger** and "
    "**Dashboard** will automatically adapt."
)

c1, c2, c3 = st.columns(3)
c1.metric("Active SOP Stages", len(st.session_state.sop_config))
c2.metric("Inquiry Events Logged", len(st.session_state.inq_log))
c3.metric("SO / Dispatch Events Logged", len(st.session_state.so_log))

st.info("Use the sidebar on the left to navigate between pages.")
