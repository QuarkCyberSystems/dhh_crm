# Copyright (c) 2026, jyothi@acube and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class InspectionRequest(Document):
	def validate(self):
		self.duplicate_check()
		self.update_opportunity_status()


	def update_opportunity_status(self):
		if not self.opportunity:
			return

		if self.status == "Scheduled":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				{
					"custom_inspection_status": "Inspection Scheduled",
					"status": "Inspection Scheduled"
				}
			)

		elif self.status == "Completed":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				{
					"custom_inspection_status": "Property Inspected",
					"status": "Property Inspected"
				}
			)


	def duplicate_check(self):
		exists = frappe.db.exists(
			"Inspection Request",
			{
				"opportunity": self.opportunity,
				"name": ["!=", self.name]
			}
		)

		if exists and self.name != exists:
			frappe.throw("An Inspection Request already exists for this Opportunity.")

	def after_insert(self):
		
		if self.status == "Scheduled" and self.inspector:
			todo = frappe.get_doc({
				"doctype": "ToDo",
				"allocated_to": self.inspector,
				"date": self.scheduled_date,
				"reference_type": "Inspection Request",
				"reference_name": self.name,
				"description": f"Inspect property for opportunity: {self.opportunity}"
			})
			todo.insert()
			self.db_set("todo", todo.name)