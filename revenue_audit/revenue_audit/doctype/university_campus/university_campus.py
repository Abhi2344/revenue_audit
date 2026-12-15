import frappe
from frappe.model.document import Document


class UniversityCampus(Document):

    def validate(self):
        if self.university:
            university_name = frappe.db.get_value(
                "University",
                self.university,
                "university_name"
            )

            if university_name and self.meta.has_field("university_name"):
                self.university_name = university_name
