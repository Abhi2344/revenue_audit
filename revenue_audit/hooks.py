app_name = "revenue_audit"
app_title = "Revenue Audit Control"
app_publisher = "Revenue Audit Contributors"
app_description = "Student-level revenue reconciliation, invoice audit and payment tracking"
app_email = "support@example.com"
app_license = "MIT"

after_install = "revenue_audit.install.after_install"

scheduler_events = {
    "daily": [
        "revenue_audit.tasks.flag_overdue_followups"
    ]
}

doctype_js = {
    "Revenue Audit Batch": "public/js/revenue_audit_batch.js"
}

# Keep audit logs and transactional records when uninstalling; do not register destructive uninstall hooks.
