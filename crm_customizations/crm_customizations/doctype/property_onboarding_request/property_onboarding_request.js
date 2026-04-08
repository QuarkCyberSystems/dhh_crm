// Copyright (c) 2026, jyothi@acube and contributors
// For license information, please see license.txt

frappe.ui.form.on('Property Onboarding Request', {
    refresh(frm) {

        // Show button only after save (important)
        if (frm.doc.status === "Completed") {

            frm.add_custom_button(__('Create Property'), function() {

                frappe.new_doc("Property", {
                    opportunity: frm.doc.opportunity,
                    landlord: frm.doc.landlord
                });

            }).css({
                "background-color": "black",
                "color": "white",
                "border": "none"
            });

        }
    }
});