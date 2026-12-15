import frappe
from frappe.model.document import Document

class UniversityCampus(Document):
    def validate(self):
        if self.university and self.university_name:
            frappe.throw("Campus university is determined by the University link.")
