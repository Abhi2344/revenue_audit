# Revenue Audit Control

A standalone Frappe application for student-level revenue reconciliation from SSP/student-list intake through university claims, confirmation, invoicing, and payment verification.

## Features

- University, campus, and academic intake masters.
- Revenue Audit Batch with student-level reconciliation rows.
- Case tracking for the sample's cases 1–17, including panel-only cases 15 and 17.
- Controlled batch progression: reconciliation → invoice audit → payment follow-up → completed.
- CSV import API for SSP/student lists.
- ERPNext Sales Invoice and Payment Entry linking and verification.
- Activity log for important state changes.
- Revenue Audit Dashboard and query reports.
- Role permissions and scheduled overdue checks.

## Compatibility

Designed for Frappe Framework / ERPNext v15 and v16. Test on a staging site before production use.

## Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app https://github.com/YOUR_GITHUB_USERNAME/revenue_audit.git
bench --site your-site install-app revenue_audit
bench --site your-site migrate
bench clear-cache
bench restart
```

If installing from a local checkout:

```bash
cd $PATH_TO_YOUR_BENCH/apps
git clone https://github.com/YOUR_GITHUB_USERNAME/revenue_audit.git
cd ..
bench --site your-site install-app revenue_audit
```

## First-time setup

1. Create University, University Campus, and Academic Intake records.
2. Create a Revenue Audit Batch and select university, campus, and intake.
3. Use **Import Student CSV** from the batch form or call the whitelisted API.
4. Reconcile each student. Set claim status and university response.
5. Mark the batch reconciliation confirmed when all eligible student claims are confirmed.
6. Create/link an ERPNext Sales Invoice and add a Revenue Invoice Audit record.
7. Verify the invoice, then track Payment Entry records and outstanding balances.
8. Complete the batch only when the verified received amount covers the invoice amount.

## CSV format

Required column: `student_id`

Supported columns:

`student_id, student_name, email, claim_reference, claim_amount, case_number, remarks`

Example:

```csv
student_id,student_name,email,claim_reference,claim_amount,case_number
STU-1001,Sample Student,student@example.com,CLM-1001,12500,3
STU-1002,Another Student,another@example.com,CLM-1002,12500,4
```

## API

Import CSV content into a saved batch:

```python
frappe.call(
    "revenue_audit.api.import_students",
    batch_name="RAB-00001",
    csv_content="student_id,student_name\nSTU-1001,Sample Student"
)
```

Get dashboard data:

```python
frappe.call("revenue_audit.api.get_dashboard_data")
```

## Business rules

- A student is considered confirmed only when claim status is `Confirmed` and university response is `Confirmed`.
- A batch cannot move to invoice audit while any student has a non-confirmed claim.
- A batch cannot be completed while invoice verification or payment verification is outstanding.
- Payment amounts are taken from submitted ERPNext Payment Entries linked through Payment References; do not manually mark an unverified receipt as paid.
- `Revenue Audit Activity` is append-only from the application UI. System Manager can inspect records.
- Case 15 and 17 are available as panel-only issue cases and do not require a workflow step.

## Roles

The app creates these roles on install:

- Revenue Audit Manager
- Revenue Audit Operator
- Revenue Audit Finance
- Revenue Audit Viewer

System Manager retains full access. Review role permissions and tailor them to your organization's segregation-of-duties policy before production.

## Tests

Run:

```bash
bench --site your-site run-tests --app revenue_audit
```

## Important production notes

This is a functional baseline, not a substitute for organization-specific accounting policy, statutory audit approval, security review, or UAT. Configure email accounts and notification templates separately. Validate currency, tax, cost-center, company, and receivable-account requirements in your ERPNext instance before generating invoices.
