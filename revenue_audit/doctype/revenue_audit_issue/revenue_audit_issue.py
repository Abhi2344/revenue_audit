from frappe.model.document import Document

class RevenueAuditIssue(Document):
    def validate(self):
        if self.case_number in (15, 17) and not self.is_panel_only:
            self.is_panel_only = 1
