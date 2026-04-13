from frappe import _

#job applicant Dashboard  connection setup

def get_opportunity_dashboard_data(data):
    data["transactions"].extend(
        [    

            {"label": _("Furnishing Service Request"), "items": ["Furnishing Service Request"]},
            {"label": _("Management Contract"), "items": ["Management Contract"]},
            {"label": _("Utilities Agreement"), "items": ["Utilities Agreement"]},
            {"label": _("Inspection Request"), "items": ["Inspection Request"]},
            {"label": _("Property Onboarding Request"), "items": ["Property Onboarding Request"]},
            {"label": _("Commission"), "items": ["Commission"]},
            {"label": _("Property"), "items": ["Property"]},
            {"label": _("Agreement"), "items": ["Agreement"]},
            {"label": _("Customer"), "items": ["Customer"]}

        


        ]
    )
    return data
