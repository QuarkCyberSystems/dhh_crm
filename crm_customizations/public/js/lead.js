frappe.ui.form.on('Lead', {
    refresh(frm) {

        frm.set_query('custom_referred_by', function() {
            return {
                filters: {
                    customer_group: "Strategic Partner"
                }
            };
        });

    }
});