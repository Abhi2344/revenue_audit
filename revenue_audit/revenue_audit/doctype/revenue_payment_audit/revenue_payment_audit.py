import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt

class RevenuePaymentAudit(Document):
    def validate(self):
        if self.payment_entry:
            pe = frappe.get_doc("Payment Entry", self.payment_entry)
            if pe.docstatus != 1:
                frappe.throw(_("Only submitted Payment Entries can be audited as received."))
            if self.sales_invoice:
                matching = [
                    ref for ref in pe.references
                    if ref.reference_doctype == "Sales Invoice"
                    and ref.reference_name == self.sales_invoice
                ]
                if not matching:
                    frappe.throw(_("The Payment Entry does not reference the selected Sales Invoice."))
                self.received_amount = sum(flt(ref.allocated_amount) for ref in matching)
            else:
                self.received_amount = pe.paid_amount
            self.company = pe.company
        if self.verified and not self.payment_entry:
            frappe.throw(_("Link a submitted Payment Entry before verifying payment."))
