import frappe
from frappe import _
from frappe.model.document import Document

class RevenueInvoiceAudit(Document):
    def validate(self):
        if self.sales_invoice:
            inv = frappe.get_doc("Sales Invoice", self.sales_invoice)
            if self.verified and inv.docstatus != 1:
                frappe.throw(_("Only a submitted Sales Invoice can be verified."))
            self.company = inv.company
            self.invoice_amount = inv.grand_total
            if self.batch and inv.get("revenue_audit_batch") and inv.revenue_audit_batch != self.batch:
                frappe.throw(_("The Sales Invoice is linked to a different Revenue Audit Batch."))
        if self.verified and not self.sales_invoice:
            frappe.throw(_("Link a Sales Invoice before marking the invoice audit verified."))
