import frappe
from frappe.model.document import Document

class RevenueAuditActivity(Document):
    def before_save(self):
        if not self.is_new() and "System Manager" not in frappe.get_roles():
            frappe.throw("Revenue Audit Activity records cannot be edited.")
