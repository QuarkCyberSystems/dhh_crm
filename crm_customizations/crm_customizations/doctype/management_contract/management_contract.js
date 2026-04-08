// Copyright (c) 2026, jyothi and contributors
// For license information, please see license.txt

frappe.ui.form.on("Management Contract", {
	refresh(frm) {
          // Check Contract Status
        if (frm.doc.contract_status === "Signed") {

            // Add Button
            frm.add_custom_button(__('Utilities Agreement'), function() {

                frappe.new_doc("Utilities Agreement", {
                    opportunity: frm.doc.opportunity,
                    landlord: frm.doc.landlord,
                });

            }).css({
                "background-color": "black",
                "color": "white",
                "border": "none"
            });

        }

	},
});
