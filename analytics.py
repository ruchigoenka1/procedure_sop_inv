# analytics.py
import pandas as pd

def build_master_view(inq_df, so_df, sop_list):
    tag_map = {s["stage_name"]: s["metric_tag"] for s in sop_list}

    so = so_df.copy()
    so["metric_tag"] = so["event_status"].map(tag_map).fillna("OPEN")

    # Group per PO_Number + SKU_Code + Lot_ID (preserves v7 split logic)
    grp = so.sort_values("log_date").groupby(["po_number", "sku_code", "lot_id"], as_index=False).agg(
        inquiry_id=("inquiry_id", "first"),
        customer_name=("customer_name", "first"),
        po_date=("po_date", "first"),
        ordered_qty=("order_qty", "max"),
        dispatched_qty=("dispatched_qty", "sum"),
        cancelled_qty=("cancelled_qty", "sum"),
        latest_status=("event_status", "last"),
        latest_tag=("metric_tag", "last"),
        latest_event_date=("log_date", "max"),
    )
    grp["open_balance_qty"] = (grp["ordered_qty"] - grp["dispatched_qty"] - grp["cancelled_qty"]).clip(lower=0)
    grp["gross_fill_pct"] = (grp["dispatched_qty"] / grp["ordered_qty"]).fillna(0) * 100
    net_denom = (grp["ordered_qty"] - grp["cancelled_qty"]).replace(0, pd.NA)
    grp["net_fill_pct"] = (grp["dispatched_qty"] / net_denom).fillna(0) * 100
    return grp
