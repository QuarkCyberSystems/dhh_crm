# Copyright (c) 2026, jyothi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class UtilitiesAgreement(Document):

    def validate(self):
        self.utility_required_check()
        self.update_opportunity()


    def utility_required_check(self):
        if self.has_coowner and not self.utilities_co_owner_details:
            frappe.throw("Please add at least one Co-Owner in Co-Owner Details")

        if not (self.electricity_account or self.water_account or self.gas_account):
            frappe.throw("At least one utility account must be entered")


        if self.utilities_co_owner_details and self.status == "Signed":

            unsigned = []
            signed_count = 0

            for row in self.utilities_co_owner_details:
                if row.signed:
                    signed_count += 1
                else:
                    unsigned.append(row.co_owner_name or f"Row {row.idx}")

            if unsigned:
                frappe.throw(
                    "All Co-Owners must sign Utilities Agreement.<br><br>"
                    "<b>Pending:</b> {}".format(", ".join(unsigned))
                )


        if self.status == "Signed":

            if not self.signed_on:
                frappe.throw("Signed On is required")

            if not self.signed_by:
                frappe.throw("Signed By is required")


            if self.utilities_co_owner_details:

                total = len(self.utilities_co_owner_details)
                signed = sum(1 for d in self.utilities_co_owner_details if d.signed)

                if signed == total:
                    self.status = "Signed"

                    if not self.signed_on:
                        self.signed_on = frappe.utils.nowdate()

                elif signed > 0:
                    self.status = "Partially Signed"



    def update_opportunity(self):   
        if self.opportunity:
            opportunity = frappe.get_doc("Opportunity", self.opportunity)
            opportunity.db_set("custom_utility_agreement_signed", 1)
