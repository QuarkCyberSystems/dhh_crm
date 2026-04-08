# Copyright (c) 2026, jyothi@acube and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Commission(Document):
	def validate(self):
		if self.amount < 0:
			frappe.throw("Commission amount cannot be negative.")
		self.duplicate_check()

	def duplicate_check(self):
		exists = frappe.db.exists("Commission", {
			# "employee": self.employee,
			"opportunity": self.opportunity,
			"name": ("!=", self.name)
		})
		if exists:
			frappe.throw("A commission entry for this employee and opportunity already exists.")