frappe.ui.form.on("Opportunity", {
    refresh(frm) {


        if (frm.doc.opportunity_type === "Partner" && frm.doc.status === "Pre Agreement") {

            let btn = frm.add_custom_button('Agreement', () => {

                frappe.new_doc('Agreement', {
                    opportunity: frm.doc.name,
                    partner_name: frm.doc.party_name
                });

            });

            $(btn).removeClass('btn-default').addClass('btn-dark');
        }
  

        // Check Contract Status
        if (frm.doc.status === "Contracts Signed") {

            // Add Button
            frm.add_custom_button(__('Property Onboarding Request'), function() {

                frappe.new_doc("Property Onboarding Request", {
                    opportunity: frm.doc.name,
                    landlord: frm.doc.party_name,
                    bdm: frm.doc.owner
                });

            }).css({
                "background-color": "black",
                "color": "white",
                "border": "none"
            });

        }

        frm.add_custom_button("Management Contract", function () {
        
            frappe.call({
                method: "frappe.client.get_list",
                args: {
                    doctype: "Management Contract",
                    filters: {
                        opportunity: frm.doc.name,
                        // contract_type: "Management Contract"
                    },
                    limit_page_length: 1
                },
                callback: function (r) {
        
                    if (r.message.length > 0) {
                        // Open existing
                        frappe.set_route("Form", "Management Contract", r.message[0].name);
                    } else {
                        // Create new
                        frappe.new_doc("Management Contract", {
                            opportunity: frm.doc.name,
                            status: "Draft",
                            contract_date: frappe.datetime.get_today()
                        });
                    }
                }
            });
        
        }, __("Create"));


        // FURNISHING AGREEMENT
        frm.add_custom_button("Furnishing service Request", function () {

            frappe.new_doc("Furnishing Service Request", {
                opportunity: frm.doc.name,
                "status": "Pending",
                "requested_by": frm.doc.owner
            });

        }, __("Create"));

    }
});