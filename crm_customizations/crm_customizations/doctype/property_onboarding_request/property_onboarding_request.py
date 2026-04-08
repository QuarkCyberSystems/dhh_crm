# Copyright (c) 2026, jyothi@acube and contributors
# For license information, please see license.txt

from os import name

import frappe
from frappe.model.document import Document


class PropertyOnboardingRequest(Document):
	def validate(self):
		self.duplicate_check()
		self.create_onboarding_todo()

	def duplicate_check(self):
		exists = frappe.db.exists("Property Onboarding Request", {
			"opportunity": self.opportunity,
			"name": ["!=", self.name]
		})

		if exists:
			frappe.throw("A Property Onboarding Request for this Opportunity already exists.")



	def create_onboarding_todo(self):

		if self.status == "Completed":
			return

		# Prevent duplicate ToDo
		if frappe.db.exists("ToDo", {
			"reference_type": "Opportunity",
			"reference_name": self.opportunity,
			"description": f"Request For Final Review-{self.opportunity}",
			"status": ("!=", "Closed")
		}):
			return

		frappe.get_doc({
			"doctype": "ToDo",
			"allocated_to": self.owner,
			"description": f"Request For Final Review-{self.opportunity}",
			"reference_type": "Opportunity",
			"reference_name": self.opportunity
		}).insert(ignore_permissions=True)