# Copyright (c) 2026, jyothi and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Agreement(Document):
	def validate(self):
		self.duplicate_check()
		self.update_opportunity_status()

	def duplicate_check(self):
		if self.name and self.name != self.get("__islocal"):
			exists = frappe.db.exists("Agreement", {
				"opportunity": self.opportunity,
				"name": ("!=", self.name),
				"docstatus": ("!=", 2)  # Exclude cancelled documents
			})
			if exists:
				frappe.throw(f"An Agreement is already exists for this opportunity.")


	def update_opportunity_status(self):
		if not self.opportunity:
			return

		if self.status == "Sent":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				"status",
				"Agreement Sent"
			)

		elif self.status == "Signed":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				"status",
				"Agreement Signed"
			)
