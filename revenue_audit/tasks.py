import frappe
from frappe.utils import getdate, today

def flag_overdue_followups():
    """Mark follow-ups overdue; does not send emails automatically."""
    rows = frappe.get_all(
        "Revenue Audit Student",
        filters={
            "parenttype": "Revenue Audit Batch",
            "parentfield": "students",
            "next_followup_date": ["<", today()],
            "claim_status": ["not in", ["Confirmed", "Rejected"]],
        },
        fields=["name", "parent", "student_id", "next_followup_date"],
    )
    for row in rows:
        frappe.get_doc({
            "doctype": "Revenue Audit Activity",
            "batch": row.parent,
            "student_row": row.name,
            "activity_type": "Follow-up Overdue",
            "description": f"Follow-up date {row.next_followup_date} has passed for student {row.student_id}.",
        }).insert(ignore_permissions=True)
