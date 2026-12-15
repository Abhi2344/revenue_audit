import frappe

ROLES = [
    "Revenue Audit Manager",
    "Revenue Audit Operator",
    "Revenue Audit Finance",
    "Revenue Audit Viewer",
]

def after_install():
    for role in ROLES:
        if not frappe.db.exists("Role", role):
            frappe.get_doc({"doctype": "Role", "role_name": role}).insert(ignore_permissions=True)
    _create_custom_fields()

def _create_custom_fields():
    if not frappe.db.exists("DocType", "Sales Invoice"):
        return
    from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
    custom_fields = {
        "Sales Invoice": [
            {
                "fieldname": "revenue_audit_batch",
                "label": "Revenue Audit Batch",
                "fieldtype": "Link",
                "options": "Revenue Audit Batch",
                "insert_after": "customer",
                "read_only": 1,
                "no_copy": 1,
            }
        ]
    }
    create_custom_fields(custom_fields, update=True)
