# pages/1_SOP_Builder.py
import pandas as pd
import streamlit as st
from state import init_state
from engine import TEMPLATES, generate_graphviz_dot

st.set_page_config(page_title="SOP Builder", layout="wide")
init_state()

st.title("1. SOP Builder")
st.caption("Pick a starting template, edit any stage or field, and watch the workflow diagram update live.")

# --- Starting Template Selector ---
c1, c2 = st.columns([3, 1])
with c1:
    chosen_template = st.selectbox("Starting Template (by Function / Business Type)", list(TEMPLATES.keys()))
with c2:
    st.write("")
    if st.button("Load Template", use_container_width=True):
        st.session_state.sop_config = [dict(row) for row in TEMPLATES[chosen_template]]
        st.success(f"Loaded '{chosen_template}'!")
        st.rerun()

# --- Live Schema Diagram (Matches Page Background) ---
st.subheader("Live Workflow Schema")
dot_code = generate_graphviz_dot(st.session_state.sop_config)
st.graphviz_chart(dot_code, use_container_width=True)

# --- Editable SOP Table ---
st.subheader("Edit Stages, Transitions & Required Fields")
sop_df = pd.DataFrame(st.session_state.sop_config)
edited_df = st.data_editor(
    sop_df,
    num_rows="dynamic",
    use_container_width=True,
    column_config={
        "phase": st.column_config.SelectboxColumn(options=["INQUIRY", "SO_DISPATCH"]),
        "metric_tag": st.column_config.SelectboxColumn(
            options=["INQUIRY", "CONVERTED", "LOST", "OPEN", "APPROVED", "HOLD", "DISPATCHED", "CANCELLED"]
        ),
    },
)

if st.button("Save & Apply SOP", type="primary"):
    st.session_state.sop_config = edited_df.to_dict(orient="records")
    st.success("SOP updated! The diagram above and Event Logger now follow your rules.")
    st.rerun()
