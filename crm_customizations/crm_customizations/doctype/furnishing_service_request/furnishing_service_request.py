# Copyright (c) 2026, jyothi@acube and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class FurnishingServiceRequest(Document):
	def validate(self):
		self.duplicate_check()
		self.update_opportunity_status()

	def duplicate_check(self):
		exists = frappe.db.exists(
			"Furnishing Service Request",
			{
				"opportunity": self.opportunity,
				"name": ["!=", self.name]
			}
		)

		if exists:
			frappe.throw("A Furnishing Service Request already exists for this Opportunity.")


	def update_opportunity_status(self):
		if not self.opportunity:
			return

		if self.agreement_status == "Sent":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				"custom_furnishing_agreement_status",
				"Sent"
			)

		elif self.agreement_status == "Signed":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				"custom_furnishing_agreement_status",
				"Signed"
			)
