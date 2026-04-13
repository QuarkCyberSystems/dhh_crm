import frappe

def create_inspection_request(doc, method):
    if doc.custom__inspection_required == 1 and not doc.is_new():

        exists = frappe.db.exists(
            "Inspection Request",
            {"opportunity": doc.name}
        )

        if exists:
            return
        
        inspection_request = frappe.get_doc({
            "doctype": "Inspection Request",
            "opportunity": doc.name,
            "party_name": doc.party_name,
            "inspector": doc.owner,
            "status": "Scheduled",
            "scheduled_date": doc.custom_scheduled_date
        })

        inspection_request.insert(ignore_permissions=True)
        doc.db_set("status", "Inspection Scheduled")
        frappe.msgprint("Inspection Request created successfully.")


#document collection todo..............

def todo_creation(doc, method):
    # Avoid running on new doc

    # Common function to create ToDo safely
    def create_todo(description):
        exists = frappe.db.exists("ToDo", {
            "reference_type": "Opportunity",
            "reference_name": doc.name,
            "description": description,
            "status": ("!=", "Cancelled")
        })

        if not exists:
            frappe.get_doc({
                "doctype": "ToDo",
                "allocated_to": doc.owner,
                "description": description,
                "reference_type": "Opportunity",
                "reference_name": doc.name
            }).insert(ignore_permissions=True)

    if doc.status == "Property Inspected" and doc.custom__inspection_required == 1:
        create_todo("Collect Documents")

    elif doc.status == "Quotation" and doc.custom__inspection_required == 0:
        create_todo("Collect Documents")





#quotation creation todo..............

def proposal_todo(doc, method):
    if doc.sales_stage != "Proposal Required":
        return

    description = f"Prepare Proposal for {doc.name}"

    # Close only matching Proposal ToDos
    existing_todos = frappe.get_all(
        "ToDo",
        filters={
            "reference_type": "Opportunity",
            "reference_name": doc.name,
            # "description": description,
            "status": "Open"
        },
        pluck="name"
    )

    for todo in existing_todos:
        frappe.db.set_value("ToDo", todo, "status", "Closed")

    # Check again if already exists (avoid duplicate)
    exists = frappe.db.exists("ToDo", {
        "reference_type": "Opportunity",
        "reference_name": doc.name,
        "description": description,
        "status": "Open"
    })

    if exists:
        return

    # Create new ToDo
    frappe.get_doc({
        "doctype": "ToDo",
        "allocated_to": doc.owner,
        "description": description,
        "reference_type": "Opportunity",
        "reference_name": doc.name,
        "status": "Open"
    }).insert(ignore_permissions=True)




def create_folder(doc, method):
    if doc.sales_stage != "Proposal Sent":
        return

    folder_name = f"Deal - {doc.name}"

    exists = frappe.db.exists("File", {
        "file_name": folder_name,
        "is_folder": 1
    })

    if not exists:
        frappe.get_doc({
            "doctype": "File",
            "file_name": folder_name,
            "is_folder": 1
        }).insert(ignore_permissions=True)

#Property onboarding todo......

def create_onboarding_todo(doc, method):

    if doc.custom_contract_status != "Signed":
        return

    # Prevent duplicate ToDo
    if frappe.db.exists("ToDo", {
        "reference_type": "Opportunity",
        "reference_name": doc.name,
        "description": f"Submit Property Onboarding Request{doc.name}",
        "status": ("!=", "Closed")
    }):
        return

    frappe.get_doc({
        "doctype": "ToDo",
        "allocated_to": doc.owner,
        "description": f"Submit Property Onboarding Request{doc.name}",
        "reference_type": "Opportunity",
        "reference_name": doc.name
    }).insert(ignore_permissions=True)




def create_commission(doc, method):

    # Run only when Closed Won
    if doc.status != "Closed Won":
        return

    # Prevent duplicate commission
    existing = frappe.db.exists("Commission", {
        "opportunity": doc.name
    })

    if existing:
        return


    quotation = frappe.db.get_value(
        "Quotation",
        {"opportunity": doc.name, "docstatus": 1},
        ["name", "grand_total"],
        as_dict=True
    )

    if not quotation:
        frappe.throw("No Submitted Quotation found for this Opportunity")

    amount = quotation.grand_total or 0
    commission_amount = amount * 0.10  # 10% example

    # =========================
    # Create Commission
    # =========================
    commission = frappe.get_doc({
        "doctype": "Commission",
        "opportunity": doc.name,
        # "party_name": doc.party_name,
        "quotation": quotation.name,
        "amount": amount,
        "commission_amount": commission_amount,
        "commission_type": doc.opportunity_type or ""
    })

    commission.insert(ignore_permissions=True)

    frappe.msgprint(f"Commission created: {commission.name}")




#partner onboarding todo..............
def create_partner_onboarding_todo(doc, method):

    # Run only for Partner pipeline
    if doc.opportunity_type != "Partner":
        return

    # Trigger only when Agreement Signed
    if doc.status != "Agreement Signed":
        return

    description = f"Initiate Partner Onboarding (Set up Account for User){doc.name}"

    # Prevent duplicate ToDo
    exists = frappe.db.exists("ToDo", {
        "reference_type": "Opportunity",
        "reference_name": doc.name,
        "description": description,
        "status": "Open"
    })

    if exists:
        return

    # manager = "manager@company.com"

    frappe.get_doc({
        "doctype": "ToDo",
        "allocated_to": doc.owner,
        "description": description,
        "reference_type": "Opportunity",
        "reference_name": doc.name
    }).insert(ignore_permissions=True)



#auto create customer when Agreement signed(Partner onboarding process)
def create_customer_on_agreement_sign(doc, method):

    # Run only for Partner pipeline
    if doc.opportunity_type != "Partner":
        return

    # Run only when Agreement Signed
    if doc.status != "Agreement Signed":
        return

    customer_name = None

    # Get customer name from Lead
    if doc.opportunity_from == "Lead" and doc.party_name:
        lead = frappe.get_doc("Lead", doc.party_name)
        customer_name = lead.lead_name 

    # Fallback (safety)
    if not customer_name:
        customer_name = doc.party_name

    # Prevent duplicate Customer
    existing_customer = frappe.db.exists("Customer", {
        "customer_name": customer_name
    })

    if existing_customer:
        return

    # Create Customer
    customer = frappe.get_doc({
        "doctype": "Customer",
        "customer_name": customer_name,
        "lead_name": doc.party_name or "",
        "opportunity_name": doc.name,
        "custom_opportunity": doc.name,
        "customer_type": "Partnership",
        "customer_group": "Strategic Partner"
    })

    customer.insert(ignore_permissions=True)
    frappe.msgprint(f"Customer {customer.name} created successfully")