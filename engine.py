# engine.py
DEFAULT_SOP = [
    # Phase 1: Inquiry-to-SO
    {
        "stage_id": "INQ_RCV", "phase": "INQUIRY",
        "stage_name": "1. Inquiry Received", "metric_tag": "INQUIRY",
        "allowed_next_stages": ["INQ_QTE", "INQ_PO", "INQ_LOST_STK", "INQ_LOST_LT"],
        "required_fields": ["inquiry_id", "customer_name", "sku_code", "inquired_qty"],
        "custom_fields": [], "owner_role": "Sales", "sla_hours": 4
    },
    {
        "stage_id": "INQ_QTE", "phase": "INQUIRY",
        "stage_name": "2. Quote Sent", "metric_tag": "INQUIRY",
        "allowed_next_stages": ["INQ_PO", "INQ_LOST_STK", "INQ_LOST_LT"],
        "required_fields": ["inquiry_id"],
        "custom_fields": ["quoted_price"], "owner_role": "Sales", "sla_hours": 24
    },
    {
        "stage_id": "INQ_PO", "phase": "INQUIRY",
        "stage_name": "3. Converted to PO", "metric_tag": "CONVERTED",
        "allowed_next_stages": [],
        "required_fields": ["inquiry_id", "converted_po_number"],
        "custom_fields": [], "owner_role": "Sales", "sla_hours": 0
    },
    {
        "stage_id": "INQ_LOST_STK", "phase": "INQUIRY",
        "stage_name": "4. Lost - Stockout / No Inventory", "metric_tag": "LOST",
        "allowed_next_stages": [],
        "required_fields": ["inquiry_id", "reason_notes"],
        "custom_fields": [], "owner_role": "Sales", "sla_hours": 0
    },
    {
        "stage_id": "INQ_LOST_LT", "phase": "INQUIRY",
        "stage_name": "5. Lost - Lead Time Too Long", "metric_tag": "LOST",
        "allowed_next_stages": [],
        "required_fields": ["inquiry_id", "reason_notes"],
        "custom_fields": [], "owner_role": "Sales", "sla_hours": 0
    },
    # Phase 2: SO-to-Dispatch
    {
        "stage_id": "SO_RCV", "phase": "SO_DISPATCH",
        "stage_name": "1. PO Received", "metric_tag": "OPEN",
        "allowed_next_stages": ["SO_APP", "SO_HOLD_PAY", "SO_HOLD_CUST"],
        "required_fields": ["po_number", "sku_code", "lot_id", "order_qty"],
        "custom_fields": [], "owner_role": "Sales Ops", "sla_hours": 4
    },
    {
        "stage_id": "SO_APP", "phase": "SO_DISPATCH",
        "stage_name": "2. Approved for Dispatch", "metric_tag": "APPROVED",
        "allowed_next_stages": ["SO_DISP", "SO_HOLD_PAY", "SO_HOLD_CUST"],
        "required_fields": ["po_number", "sku_code", "lot_id", "order_qty"],
        "custom_fields": [], "owner_role": "Finance", "sla_hours": 8
    },
    {
        "stage_id": "SO_HOLD_PAY", "phase": "SO_DISPATCH",
        "stage_name": "3. On Hold - Payment", "metric_tag": "HOLD",
        "allowed_next_stages": ["SO_APP", "SO_CANC"],
        "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
        "custom_fields": [], "owner_role": "Finance", "sla_hours": 48
    },
    {
        "stage_id": "SO_HOLD_CUST", "phase": "SO_DISPATCH",
        "stage_name": "4. On Hold - Customer Request", "metric_tag": "HOLD",
        "allowed_next_stages": ["SO_APP", "SO_CANC"],
        "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
        "custom_fields": [], "owner_role": "Sales Ops", "sla_hours": 72
    },
    {
        "stage_id": "SO_DISP", "phase": "SO_DISPATCH",
        "stage_name": "7. Dispatched (Final)", "metric_tag": "DISPATCHED",
        "allowed_next_stages": [],
        "required_fields": ["po_number", "sku_code", "lot_id", "dispatched_qty", "invoice_number"],
        "custom_fields": ["transporter_name", "lr_number"], "owner_role": "Warehouse", "sla_hours": 24
    },
]

def get_next_stages(sop_list, current_stage_id):
    stage_map = {s["stage_id"]: s for s in sop_list}
    curr = stage_map.get(current_stage_id)
    if not curr:
        return []
    return [stage_map[sid] for sid in curr["allowed_next_stages"] if sid in stage_map]
