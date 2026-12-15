frappe.ui.form.on("Revenue Audit Batch", {
    refresh(frm) {
        if (!frm.is_new()) {
            frm.add_custom_button(__("Refresh Financials"), () => {
                frm.call("refresh_financials").then(() => frm.reload_doc());
            });
        }
        if (!frm.is_new()) {
            frm.add_custom_button(__("Import Student CSV"), () => {
                const d = new frappe.ui.Dialog({
                    title: __("Import Student CSV"),
                    fields: [{
                        fieldname: "csv_content",
                        fieldtype: "Code",
                        options: "Text",
                        label: __("CSV Content"),
                        reqd: 1
                    }],
                    primary_action_label: __("Import"),
                    primary_action(values) {
                        frappe.call({
                            method: "revenue_audit.api.import_students",
                            args: { batch_name: frm.doc.name, csv_content: values.csv_content },
                            freeze: true,
                            freeze_message: __("Importing students...")
                        }).then(r => {
                            frappe.show_alert({message: __("Imported {0} students", [r.message.imported]), indicator: "green"});
                            d.hide();
                            frm.reload_doc();
                        });
                    }
                });
                d.show();
            });
        }
    }
});
