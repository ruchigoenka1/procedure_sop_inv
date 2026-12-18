# pages/1_SOP_Builder.py
import pandas as pd
import streamlit as st
from state import init_state

st.set_page_config(page_title="SOP Builder", layout="wide")
init_state()

st.title("1. SOP Builder")
st.caption("Edit, add, or reorder stages. The rest of the app reshapes automatically.")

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
    st.success("SOP updated. Navigate to Event Logger or Dashboard to see changes.")
