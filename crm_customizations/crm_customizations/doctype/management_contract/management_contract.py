# Copyright (c) 2026, jyothi and contributors
# For license information, please see license.txt

from pydoc import doc

import frappe
from frappe.model.document import Document


class ManagementContract(Document):
	def validate(self):
		self.duplicate_check()
		self.sign_validate()
		self.co_owner_validate()
		self.update_opportunity_status()



	def duplicate_check(self):
		exists = frappe.db.exists(
			"Management Contract",
			{
				"opportunity": self.opportunity,
				"name": ["!=", self.name]
			}
		)

		if exists and self.name != exists:
			frappe.throw("A Management Contract already exists for this Opportunity.")


	def update_opportunity_status(self):

		if not self.opportunity:
			return

		if self.contract_status == "Sent":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				{
					"custom_contract_status": "Sent",
					"status": "Contracts Sent"
				}
			)

		elif self.contract_status == "Signed":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				{
					"custom_contract_status": "Signed",
					"status": "Contracts Signed"
				}
			)
		elif self.contract_status == "Partially Signed":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				"custom_contract_status",
				"Partially Signed"
			)


		elif self.contract_status == "Cancelled":
			frappe.db.set_value(
				"Opportunity",
				self.opportunity,
				"custom_contract_status",
				"Cancelled"
			)



	def sign_validate(self):

		# ✅ 1. Main Contract Signed Validation
		if self.contract_status == "Signed":

			if not self.signed_on:
				frappe.throw("Signed On date is mandatory when Contract Status is Signed")

			if not self.signed_by:
				frappe.throw("Signed By is mandatory when Contract Status is Signed")

		# ✅ 2. Co-Owner Validation
		if self.has_coowner:

			if not self.contract_co_owner_details:
				frappe.throw("Please add at least one Co-Owner")

	


	def co_owner_validate(self):

	
		if self.has_coowner:

			if not self.contract_co_owner_details:
				frappe.throw("Please add at least one Co-Owner in Co-Owner Details")
		
		if self.contract_status == "Signed" and self.has_coowner:

			unsigned_co_owners = []
			signed_count = 0
			total_count = len(self.contract_co_owner_details)

			for row in self.contract_co_owner_details:
				if row.signed:
					signed_count += 1
				else:
					unsigned_co_owners.append(row.co_owner_name or f"Row {row.idx}")

			# ❌ If ANY co-owner not signed → block
			if unsigned_co_owners:
				frappe.throw(
					"All Co-Owners must be signed before proceeding.<br><br>"
					"<b>Pending:</b> {}".format(", ".join(unsigned_co_owners))
				)


			if self.has_coowner and self.contract_co_owner_details:

				total = len(self.contract_co_owner_details)
				signed = sum(1 for d in self.contract_co_owner_details if d.signed)

				# Auto update status based on signing progress
				if signed == total:
					self.contract_status = "Signed"

					# Auto set Signed On if missing
					if not self.signed_on:
						self.signed_on = frappe.utils.nowdate()

				elif signed > 0:
					self.contract_status = "Partially Signed"

