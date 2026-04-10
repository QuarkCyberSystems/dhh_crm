import frappe
from frappe.utils import nowdate, add_days




def create_todo_for_contacted_lead(doc, method):

    if doc.status != "Contacted":
        return

    description = f"Qualify Lead: {doc.name}"

    exists = frappe.db.exists(
        "ToDo",
        {
            "reference_type": "Lead",
            "reference_name": doc.name,
            "description": description,
            "status": ["not in", ["Closed", "Cancelled"]]
        }
    )

    if exists:
        return

    frappe.get_doc({
        "doctype": "ToDo",
        "allocated_to": doc.owner,
        "description": description,
        "reference_type": "Lead",
        "reference_name": doc.name
    }).insert(ignore_permissions=True)



def create_opportunity_from_lead(doc, method):

    # Run only when Lead is Converted
    if doc.status != "Converted":
        return

    # Set status & type
    if doc.type == "Partner":
        status = "Pre Agreement"
    else:
        status = "Open"

    # Prevent duplicate Opportunity
    existing_opportunity = frappe.db.exists(
        "Opportunity",
        {
            "opportunity_from": "Lead",
            "party_name": doc.name,
        }
    )

    if existing_opportunity:
        return

    # Create Opportunity
    opportunity = frappe.get_doc({
        "doctype": "Opportunity",
        "opportunity_from": "Lead",
        "party_name": doc.name,
        "status": status,
        "opportunity_type": doc.type or "",
        "sales_stage": "Proposal Required"
    })

    opportunity.insert(ignore_permissions=True)

    frappe.msgprint(f"Opportunity {opportunity.name} created successfully")

# def create_opportunity_from_lead(doc, method):

#     # Run only when Lead is Converted
#     if doc.status != "Converted":
#         return

#     # Prevent duplicate Opportunity (ignore cancelled)
#     existing_opportunity = frappe.db.exists(
#         "Opportunity",
#         {
#             "opportunity_from": "Lead",
#             "party_name": doc.name,
#             # "docstatus": ["!=", 2]
#         }
#     )

#     if existing_opportunity:
#         return

#     # Determine customer name safely
#     # customer_name = doc.company_name or doc.lead_name

#     # Create Opportunity
#     opportunity = frappe.get_doc({
#         "doctype": "Opportunity",
#         "opportunity_from": "Lead",
#         "party_name": doc.name,
#         "sales_stage": "Proposal Required",
#         # "customer_name": customer_name,
#         # "opportunity_name": customer_name,
#         "status": "Open"
#     })

#     opportunity.insert(ignore_permissions=True)

#     # Optional: Link back to Lead
#     frappe.msgprint(f"Opportunity {opportunity.name} created")




def create_followup_todo(doc, method):


    # Run only when status changes to Engaged
    if doc.workflow_state == "Engaged":
        # 🔴

        # 🔴 Step 1: Close all existing open ToDos
        todos = frappe.get_all(
            "ToDo",
            filters={
                "reference_type": "Lead",
                "reference_name": doc.name,
                "status": ["!=", "Cancelled"]
            },
            fields=["name", "status"]
        )

        for t in todos:
            todo_doc = frappe.get_doc("ToDo", t.name)

            # Close only if not already closed
            if todo_doc.status not in ["Closed", "Cancelled"]:
                todo_doc.status = "Closed"
                todo_doc.save(ignore_permissions=True)

        # 🟢 Step 2: Create new Follow-up ToDo
        frappe.get_doc({
            "doctype": "ToDo",
            "allocated_to": doc.owner,
            "description": f"Follow up with {doc.lead_name or doc.name}",
            "reference_type": "Lead",
            "reference_name": doc.name,
            "priority": "Medium",
            "date": add_days(nowdate(), 2)
        }).insert(ignore_permissions=True)




