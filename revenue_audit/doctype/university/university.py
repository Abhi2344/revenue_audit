import frappe
from frappe.model.document import Document

class University(Document):
    def validate(self):
        self.university_name = (self.university_name or "").strip()
