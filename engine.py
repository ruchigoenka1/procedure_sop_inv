# engine.py
TEMPLATES = {
    "Standard Distribution (v7 Default)": [
        # Phase 1: Inquiry-to-SO
        {"stage_id": "INQ_RCV", "phase": "INQUIRY", "stage_name": "1. Inquiry Received", "metric_tag": "INQUIRY",
         "allowed_next_stages": ["INQ_QTE", "INQ_PO", "INQ_LOST_STK", "INQ_LOST_LT"],
         "required_fields": ["inquiry_id", "customer_name", "sku_code", "inquired_qty"],
         "custom_fields": [], "owner_role": "Sales", "sla_hours": 4},
        {"stage_id": "INQ_QTE", "phase": "INQUIRY", "stage_name": "2. Quote Sent", "metric_tag": "INQUIRY",
         "allowed_next_stages": ["INQ_PO", "INQ_LOST_STK", "INQ_LOST_LT"],
         "required_fields": ["inquiry_id"],
         "custom_fields": ["quoted_price"], "owner_role": "Sales", "sla_hours": 24},
        {"stage_id": "INQ_PO", "phase": "INQUIRY", "stage_name": "3. Converted to PO", "metric_tag": "CONVERTED",
         "allowed_next_stages": [],
         "required_fields": ["inquiry_id", "converted_po_number"],
         "custom_fields": [], "owner_role": "Sales", "sla_hours": 0},
        {"stage_id": "INQ_LOST_STK", "phase": "INQUIRY", "stage_name": "4. Lost - Stockout", "metric_tag": "LOST",
         "allowed_next_stages": [],
         "required_fields": ["inquiry_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Sales", "sla_hours": 0},
        {"stage_id": "INQ_LOST_LT", "phase": "INQUIRY", "stage_name": "5. Lost - Lead Time", "metric_tag": "LOST",
         "allowed_next_stages": [],
         "required_fields": ["inquiry_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Sales", "sla_hours": 0},
        # Phase 2: SO-to-Dispatch
        {"stage_id": "SO_RCV", "phase": "SO_DISPATCH", "stage_name": "1. PO Received", "metric_tag": "OPEN",
         "allowed_next_stages": ["SO_APP", "SO_HOLD_PAY", "SO_HOLD_CUST"],
         "required_fields": ["po_number", "sku_code", "lot_id", "order_qty"],
         "custom_fields": [], "owner_role": "Sales Ops", "sla_hours": 4},
        {"stage_id": "SO_APP", "phase": "SO_DISPATCH", "stage_name": "2. Approved for Dispatch", "metric_tag": "APPROVED",
         "allowed_next_stages": ["SO_DISP", "SO_HOLD_PAY", "SO_HOLD_CUST"],
         "required_fields": ["po_number", "sku_code", "lot_id", "order_qty"],
         "custom_fields": [], "owner_role": "Finance", "sla_hours": 8},
        {"stage_id": "SO_HOLD_PAY", "phase": "SO_DISPATCH", "stage_name": "3. On Hold - Payment", "metric_tag": "HOLD",
         "allowed_next_stages": ["SO_APP", "SO_CANC"],
         "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Finance", "sla_hours": 48},
        {"stage_id": "SO_HOLD_CUST", "phase": "SO_DISPATCH", "stage_name": "4. On Hold - Customer Req.", "metric_tag": "HOLD",
         "allowed_next_stages": ["SO_APP", "SO_CANC"],
         "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Sales Ops", "sla_hours": 72},
        {"stage_id": "SO_DISP", "phase": "SO_DISPATCH", "stage_name": "7. Dispatched (Final)", "metric_tag": "DISPATCHED",
         "allowed_next_stages": [],
         "required_fields": ["po_number", "sku_code", "lot_id", "dispatched_qty", "invoice_number"],
         "custom_fields": ["transporter_name", "lr_number"], "owner_role": "Warehouse", "sla_hours": 24},
        {"stage_id": "SO_CANC", "phase": "SO_DISPATCH", "stage_name": "8. Cancelled", "metric_tag": "CANCELLED",
         "allowed_next_stages": [],
         "required_fields": ["po_number", "sku_code", "lot_id", "cancelled_qty", "reason_notes"],
         "custom_fields": [], "owner_role": "Sales Ops", "sla_hours": 0},
    ],
    "Made-to-Order / Manufacturing": [
        {"stage_id": "INQ_RCV", "phase": "INQUIRY", "stage_name": "1. RFQ Received", "metric_tag": "INQUIRY",
         "allowed_next_stages": ["INQ_COST", "INQ_LOST"], "required_fields": ["inquiry_id", "customer_name", "sku_code", "inquired_qty"],
         "custom_fields": ["drawing_rev"], "owner_role": "Sales", "sla_hours": 8},
        {"stage_id": "INQ_COST", "phase": "INQUIRY", "stage_name": "2. Costing & Quote Sent", "metric_tag": "INQUIRY",
         "allowed_next_stages": ["INQ_PO", "INQ_LOST"], "required_fields": ["inquiry_id"],
         "custom_fields": ["quoted_price", "lead_time_days"], "owner_role": "Engineering", "sla_hours": 48},
        {"stage_id": "INQ_PO", "phase": "INQUIRY", "stage_name": "3. PO Confirmed", "metric_tag": "CONVERTED",
         "allowed_next_stages": [], "required_fields": ["inquiry_id", "converted_po_number"],
         "custom_fields": [], "owner_role": "Sales", "sla_hours": 0},
        {"stage_id": "INQ_LOST", "phase": "INQUIRY", "stage_name": "4. Lost Quote", "metric_tag": "LOST",
         "allowed_next_stages": [], "required_fields": ["inquiry_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Sales", "sla_hours": 0},
        {"stage_id": "SO_RCV", "phase": "SO_DISPATCH", "stage_name": "1. Work Order Created", "metric_tag": "OPEN",
         "allowed_next_stages": ["SO_PROD", "SO_HOLD_MAT"], "required_fields": ["po_number", "sku_code", "lot_id", "order_qty"],
         "custom_fields": ["work_order_no"], "owner_role": "PPC", "sla_hours": 8},
        {"stage_id": "SO_HOLD_MAT", "phase": "SO_DISPATCH", "stage_name": "2. Hold - Raw Material", "metric_tag": "HOLD",
         "allowed_next_stages": ["SO_PROD", "SO_CANC"], "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Procurement", "sla_hours": 72},
        {"stage_id": "SO_PROD", "phase": "SO_DISPATCH", "stage_name": "3. In Production / QA", "metric_tag": "APPROVED",
         "allowed_next_stages": ["SO_DISP"], "required_fields": ["po_number", "sku_code", "lot_id"],
         "custom_fields": ["qc_cert_no"], "owner_role": "Production", "sla_hours": 120},
        {"stage_id": "SO_DISP", "phase": "SO_DISPATCH", "stage_name": "4. Dispatched", "metric_tag": "DISPATCHED",
         "allowed_next_stages": [], "required_fields": ["po_number", "sku_code", "lot_id", "dispatched_qty", "invoice_number"],
         "custom_fields": ["transporter_name"], "owner_role": "Dispatch", "sla_hours": 24},
        {"stage_id": "SO_CANC", "phase": "SO_DISPATCH", "stage_name": "5. Cancelled", "metric_tag": "CANCELLED",
         "allowed_next_stages": [], "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
         "custom_fields": [], "owner_role": "PPC", "sla_hours": 0},
    ],
    "E-Commerce / D2C Fast Track": [
        {"stage_id": "INQ_RCV", "phase": "INQUIRY", "stage_name": "1. Cart / Lead Created", "metric_tag": "INQUIRY",
         "allowed_next_stages": ["INQ_PO", "INQ_LOST"], "required_fields": ["inquiry_id", "sku_code", "inquired_qty"],
         "custom_fields": ["channel"], "owner_role": "System", "sla_hours": 1},
        {"stage_id": "INQ_PO", "phase": "INQUIRY", "stage_name": "2. Order Paid", "metric_tag": "CONVERTED",
         "allowed_next_stages": [], "required_fields": ["inquiry_id", "converted_po_number"],
         "custom_fields": [], "owner_role": "System", "sla_hours": 0},
        {"stage_id": "INQ_LOST", "phase": "INQUIRY", "stage_name": "3. Abandoned / OOS", "metric_tag": "LOST",
         "allowed_next_stages": [], "required_fields": ["inquiry_id", "reason_notes"],
         "custom_fields": [], "owner_role": "System", "sla_hours": 0},
        {"stage_id": "SO_RCV", "phase": "SO_DISPATCH", "stage_name": "1. Order Confirmed", "metric_tag": "OPEN",
         "allowed_next_stages": ["SO_PACK", "SO_CANC"], "required_fields": ["po_number", "sku_code", "lot_id", "order_qty"],
         "custom_fields": [], "owner_role": "WMS", "sla_hours": 2},
        {"stage_id": "SO_PACK", "phase": "SO_DISPATCH", "stage_name": "2. Picked & Packed", "metric_tag": "APPROVED",
         "allowed_next_stages": ["SO_DISP"], "required_fields": ["po_number", "sku_code", "lot_id"],
         "custom_fields": ["awb_number"], "owner_role": "Warehouse", "sla_hours": 6},
        {"stage_id": "SO_DISP", "phase": "SO_DISPATCH", "stage_name": "3. Handed to Courier", "metric_tag": "DISPATCHED",
         "allowed_next_stages": [], "required_fields": ["po_number", "sku_code", "lot_id", "dispatched_qty", "invoice_number"],
         "custom_fields": ["courier_partner"], "owner_role": "Dispatch", "sla_hours": 12},
        {"stage_id": "SO_CANC", "phase": "SO_DISPATCH", "stage_name": "4. Cancelled", "metric_tag": "CANCELLED",
         "allowed_next_stages": [], "required_fields": ["po_number", "sku_code", "lot_id", "reason_notes"],
         "custom_fields": [], "owner_role": "Support", "sla_hours": 0},
    ],
}

DEFAULT_SOP = TEMPLATES["Standard Distribution (v7 Default)"]


def get_next_stages(sop_list, current_stage_id):
    stage_map = {s["stage_id"]: s for s in sop_list}
    curr = stage_map.get(current_stage_id)
    if not curr:
        return []
    return [stage_map[sid] for sid in curr.get("allowed_next_stages", []) if sid in stage_map]


def generate_graphviz_dot(sop_list):
    """Builds a Graphviz DOT diagram with transparent background to match the page."""
    lines = [
        "digraph SOPFlow {",
        '  graph [rankdir=LR, bgcolor="transparent", pad="0.2", nodesep="0.4", ranksep="0.6"];',
        '  node [shape=box, style="rounded", fontname="Sans", fontsize=10, color="#2563EB", fontcolor="#1E3A8A", fillcolor="transparent", penwidth=1.4];',
        '  edge [color="#2563EB", arrowsize=0.7];',
    ]

    for phase, label in [("INQUIRY", "Phase 1: Inquiry-to-SO"), ("SO_DISPATCH", "Phase 2: SO-to-Dispatch")]:
        lines.append(f'  subgraph cluster_{phase} {{')
        lines.append(f'    label="{label}"; style="dashed,rounded"; color="#3B82F6"; fontcolor="#1D4ED8"; fontsize=11;')
        for s in sop_list:
            if s["phase"] == phase:
                node_label = f'{s["stage_name"]}\\n[{s["metric_tag"]}]'
                lines.append(f'    "{s["stage_id"]}" [label="{node_label}"];')
        lines.append("  }")

    # Edges inside phases
    for s in sop_list:
        for nxt in s.get("allowed_next_stages", []):
            lines.append(f'  "{s["stage_id"]}" -> "{nxt}";')

    # Bridge from Inquiry CONVERTED stage to first SO_DISPATCH stage
    converted = [s["stage_id"] for s in sop_list if s["phase"] == "INQUIRY" and s["metric_tag"] == "CONVERTED"]
    so_starts = [s["stage_id"] for s in sop_list if s["phase"] == "SO_DISPATCH" and s["metric_tag"] == "OPEN"]
    if converted and so_starts:
        lines.append(f'  "{converted[0]}" -> "{so_starts[0]}" [label="PO_Number", fontname="Sans", fontsize=8, fontcolor="#475569", style=bold];')

    lines.append("}")
    return "\n".join(lines)
