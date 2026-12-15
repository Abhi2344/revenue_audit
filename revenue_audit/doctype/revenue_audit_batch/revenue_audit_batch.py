import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt

class RevenueAuditBatch(Document):
    def validate(self):
        self._validate_student_rows()
        self._calculate_totals()
        self._validate_stage()

    def on_update(self):
        if self.has_value_changed("status"):
            frappe.get_doc({
                "doctype": "Revenue Audit Activity",
                "batch": self.name,
                "activity_type": "Batch Status Changed",
                "description": f"Batch status changed to {self.status}.",
            }).insert(ignore_permissions=True)

    def _validate_student_rows(self):
        seen = set()
        for row in self.students:
            if not row.student_id:
                frappe.throw(_("Student ID is mandatory for every student row."))
            if row.student_id in seen:
                frappe.throw(_("Duplicate Student ID {0} in this batch.").format(row.student_id))
            seen.add(row.student_id)
            if row.case_number and (int(row.case_number) < 1 or int(row.case_number) > 17):
                frappe.throw(_("Case number must be between 1 and 17."))

    def _calculate_totals(self):
        self.total_students = len(self.students)
        self.confirmed_students = sum(
            1 for r in self.students
            if r.claim_status == "Confirmed" and r.university_response == "Confirmed"
        )
        self.pending_students = self.total_students - self.confirmed_students
        self.total_claim_amount = sum(flt(r.claim_amount) for r in self.students)
        self.outstanding_amount = max(
            flt(self.total_invoice_amount) - flt(self.total_received_amount), 0
        )

    def _validate_stage(self):
        if self.status in ("Ready for Invoicing", "Invoice Audit", "Payment Follow-up", "Completed"):
            if self.total_students and self.confirmed_students != self.total_students:
                frappe.throw(_("All students must have confirmed claims before this batch can enter invoicing."))
        if self.status in ("Payment Follow-up", "Completed"):
            verified = frappe.get_all(
                "Revenue Invoice Audit",
                filters={"batch": self.name, "verified": 1},
                limit=1,
            )
            if not verified:
                frappe.throw(_("At least one verified Revenue Invoice Audit is required before payment follow-up."))
        if self.status == "Completed":
            if flt(self.outstanding_amount) > 0:
                frappe.throw(_("A batch cannot be completed while invoice outstanding amount remains."))

    @frappe.whitelist()
    def refresh_financials(self):
        self.total_invoice_amount = sum(
            flt(x.invoice_amount) for x in frappe.get_all(
                "Revenue Invoice Audit", filters={"batch": self.name, "verified": 1},
                fields=["invoice_amount"]
            )
        )
        self.total_received_amount = sum(
            flt(x.received_amount) for x in frappe.get_all(
                "Revenue Payment Audit", filters={"batch": self.name, "verified": 1},
                fields=["received_amount"]
            )
        )
        self.save()
        return {
            "invoice_amount": self.total_invoice_amount,
            "received_amount": self.total_received_amount,
            "outstanding_amount": self.outstanding_amount,
        }
