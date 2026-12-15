import csv
import io
import frappe
from frappe import _
from frappe.utils import flt

@frappe.whitelist()
def import_students(batch_name, csv_content):
    """Import student rows from CSV text into a draft Revenue Audit Batch."""
    batch = frappe.get_doc("Revenue Audit Batch", batch_name)
    batch.check_permission("write")
    if batch.docstatus != 0:
        frappe.throw(_("Students can only be imported into a draft batch."))

    reader = csv.DictReader(io.StringIO(csv_content or ""))
    if not reader.fieldnames or "student_id" not in [x.strip().lower() for x in reader.fieldnames]:
        frappe.throw(_("CSV must contain a student_id column."))

    # Normalize headings to lowercase and reject duplicate student IDs in the same batch.
    existing = {row.student_id for row in batch.students if row.student_id}
    imported = 0
    for raw in reader:
        row = {str(k or "").strip().lower(): (v or "").strip() for k, v in raw.items()}
        student_id = row.get("student_id")
        if not student_id:
            continue
        if student_id in existing:
            continue
        batch.append("students", {
            "student_id": student_id,
            "student_name": row.get("student_name"),
            "email": row.get("email"),
            "claim_reference": row.get("claim_reference"),
            "claim_amount": flt(row.get("claim_amount")),
            "case_number": row.get("case_number"),
            "remarks": row.get("remarks"),
            "claim_status": "Not Started",
            "university_response": "Pending",
            "invoice_status": "Not Invoiced",
            "payment_status": "Not Due",
        })
        existing.add(student_id)
        imported += 1

    batch.save()
    _log(batch.name, "Student Import", f"Imported {imported} student(s) from CSV.")
    return {"imported": imported, "total_students": len(batch.students)}

@frappe.whitelist()
def get_dashboard_data(company=None):
    frappe.has_permission("Revenue Audit Batch", "read", throw=True)
    filters = {"company": company} if company else {}
    batches = frappe.get_all(
        "Revenue Audit Batch",
        filters=filters,
        fields=["name", "status", "total_students", "confirmed_students",
                "pending_students", "total_claim_amount", "total_invoice_amount",
                "total_received_amount", "outstanding_amount", "university",
                "campus", "academic_intake"],
        order_by="modified desc",
        limit_page_length=100,
    )
    totals = {
        "batches": len(batches),
        "students": sum(x.total_students or 0 for x in batches),
        "confirmed": sum(x.confirmed_students or 0 for x in batches),
        "pending": sum(x.pending_students or 0 for x in batches),
        "claimed": sum(x.total_claim_amount or 0 for x in batches),
        "invoiced": sum(x.total_invoice_amount or 0 for x in batches),
        "received": sum(x.total_received_amount or 0 for x in batches),
        "outstanding": sum(x.outstanding_amount or 0 for x in batches),
    }
    return {"totals": totals, "batches": batches}

def _log(batch, activity_type, description):
    frappe.get_doc({
        "doctype": "Revenue Audit Activity",
        "batch": batch,
        "activity_type": activity_type,
        "description": description,
    }).insert(ignore_permissions=True)
