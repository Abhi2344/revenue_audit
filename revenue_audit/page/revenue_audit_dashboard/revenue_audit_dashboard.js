frappe.pages['revenue-audit-dashboard'].on_page_load = function(wrapper) {
    const page = frappe.ui.make_app_page({
        parent: wrapper,
        title: __('Revenue Audit Dashboard'),
        single_column: true
    });
    page.main.html('<div class="revenue-audit-dashboard"><div class="text-muted">Loading revenue audit metrics...</div></div>');
    frappe.call('revenue_audit.api.get_dashboard_data').then(r => {
        const data = r.message || {totals: {}, batches: []};
        const t = data.totals;
        const cards = [
            ['Batches', t.batches || 0],
            ['Students', t.students || 0],
            ['Confirmed Students', t.confirmed || 0],
            ['Pending Students', t.pending || 0],
            ['Claimed', format_currency(t.claimed || 0)],
            ['Invoiced', format_currency(t.invoiced || 0)],
            ['Received', format_currency(t.received || 0)],
            ['Outstanding', format_currency(t.outstanding || 0)]
        ];
        let html = '<div class="row">';
        cards.forEach(c => {
            html += `<div class="col-sm-3"><div class="number-card"><div class="number-card-label">${frappe.utils.escape_html(c[0])}</div><div class="number-card-value">${frappe.utils.escape_html(String(c[1]))}</div></div></div>`;
        });
        html += '</div><h4 class="mt-5">Recent Audit Batches</h4><div class="table-responsive"><table class="table table-bordered"><thead><tr><th>Batch</th><th>University</th><th>Intake</th><th>Status</th><th>Students</th><th>Outstanding</th></tr></thead><tbody>';
        (data.batches || []).forEach(b => {
            html += `<tr><td><a href="/app/revenue-audit-batch/${encodeURIComponent(b.name)}">${frappe.utils.escape_html(b.name)}</a></td><td>${frappe.utils.escape_html(b.university || '')}</td><td>${frappe.utils.escape_html(b.academic_intake || '')}</td><td>${frappe.utils.escape_html(b.status || '')}</td><td>${b.total_students || 0}</td><td>${format_currency(b.outstanding_amount || 0)}</td></tr>`;
        });
        html += '</tbody></table></div>';
        page.main.find('.revenue-audit-dashboard').html(html);
    });
};
