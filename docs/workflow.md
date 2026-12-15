# Workflow mapping

| Sample step | Revenue Audit implementation | Completion condition |
|---|---|---|
| 1. SSP list | CSV import into batch student table | Student rows imported and duplicates skipped |
| 2. Claim | Student claim reference/status | Claim submitted for each student |
| 3. University answers | University response per student | Confirmed / unconfirmed / rejected recorded |
| 4. Chase university | Follow-up dates and activity log | Reminder recorded; response updated |
| 5. Check students | Student-level verification and issue record | Student data corrected or exception raised |
| 6. Resend, re-check | Claim status and resend activity | University response rechecked |
| 7. Invoice | ERPNext Sales Invoice + Revenue Invoice Audit | Invoice linked to batch |
| 8. Invoice checks | Invoice verification flag and remarks | Invoice audit verified |
| 9. Payment chase | Outstanding amount and follow-up dates | Receivable followed up |
| 10. Payment lands | Submitted Payment Entry + Revenue Payment Audit | Receipt verified; outstanding refreshed |

Cases 11–14 and 16 can be recorded as issue records. Cases 15 and 17 are flagged as panel-only by default and do not advance the main workflow.
