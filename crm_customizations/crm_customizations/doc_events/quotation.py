import frappe

def update_opportunity_on_quote_submit(doc, method):
    if doc.opportunity:
        frappe.db.set_value(
            "Opportunity",
            doc.opportunity,
            "sales_stage",
            "Quotation Submitted"
        )