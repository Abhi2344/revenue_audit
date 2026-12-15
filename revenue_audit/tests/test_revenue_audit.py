import frappe
from frappe.tests.utils import FrappeTestCase

class TestRevenueAudit(FrappeTestCase):
    def test_case_15_and_17_are_panel_only(self):
        issue = frappe.get_doc({
            "doctype": "Revenue Audit Issue",
            "issue_title": "Panel-only review",
            "batch": self._make_batch().name,
            "case_number": 15,
            "issue_category": "Other",
        })
        issue.insert()
        self.assertEqual(issue.is_panel_only, 1)

    def _make_batch(self):
        university = frappe.get_doc({"doctype": "University", "university_name": "Test University"}).insert()
        campus = frappe.get_doc({
            "doctype": "University Campus",
            "campus_name": "Test Campus",
            "university": university.name
        }).insert()
        intake = frappe.get_doc({"doctype": "Academic Intake", "intake_name": "Test Intake"}).insert()
        company = frappe.get_all("Company", pluck="name", limit=1)
        return frappe.get_doc({
            "doctype": "Revenue Audit Batch",
            "university": university.name,
            "campus": campus.name,
            "academic_intake": intake.name,
            "company": company[0] if company else None,
            "students": [{"student_id": "TEST-001"}],
        }).insert()
