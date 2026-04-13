app_name = "crm_customizations"
app_title = "Crm Customizations"
app_publisher = "jyothi"
app_description = "This app is for Crm management"
app_email = "jyothi.p@quarkcs.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "crm_customizations",
# 		"logo": "/assets/crm_customizations/logo.png",
# 		"title": "Crm Customizations",
# 		"route": "/crm_customizations",
# 		"has_permission": "crm_customizations.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/crm_customizations/css/crm_customizations.css"
# app_include_js = "/assets/crm_customizations/js/crm_customizations.js"

# include js, css files in header of web template
# web_include_css = "/assets/crm_customizations/css/crm_customizations.css"
# web_include_js = "/assets/crm_customizations/js/crm_customizations.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "crm_customizations/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
        "Opportunity" : "public/js/opportunity.js",
        "Lead": "public/js/lead.js"
    }
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "crm_customizations/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "crm_customizations.utils.jinja_methods",
# 	"filters": "crm_customizations.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "crm_customizations.install.before_install"
# after_install = "crm_customizations.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "crm_customizations.uninstall.before_uninstall"
# after_uninstall = "crm_customizations.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "crm_customizations.utils.before_app_install"
# after_app_install = "crm_customizations.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "crm_customizations.utils.before_app_uninstall"
# after_app_uninstall = "crm_customizations.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "crm_customizations.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	"Opportunity": {
		"validate": 
            [
                "crm_customizations.crm_customizations.doc_events.opportunity.create_inspection_request",
                "crm_customizations.crm_customizations.doc_events.opportunity.todo_creation",
                # "crm_customizations.crm_customizations.doc_events.opportunity.proposal_todo",
                "crm_customizations.crm_customizations.doc_events.opportunity.create_folder",
                "crm_customizations.crm_customizations.doc_events.opportunity.create_onboarding_todo"
            ],
        "after_insert": [
            "crm_customizations.crm_customizations.doc_events.opportunity.proposal_todo"
            ],

        "on_update": 
            [
                "crm_customizations.crm_customizations.doc_events.opportunity.create_commission",
                "crm_customizations.crm_customizations.doc_events.opportunity.create_partner_onboarding_todo",
                "crm_customizations.crm_customizations.doc_events.opportunity.create_customer_on_agreement_sign"
            ]
	},

    "Lead": {
            "validate": 
            [
                "crm_customizations.crm_customizations.doc_events.lead.create_todo_for_contacted_lead",
                "crm_customizations.crm_customizations.doc_events.lead.create_followup_todo",
                "crm_customizations.crm_customizations.doc_events.lead.create_opportunity_from_lead"
            ]

    },
    "Quotation": {
            "on_submit": "crm_customizations.crm_customizations.doc_events.quotation.update_opportunity_on_quote_submit"
    }
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"crm_customizations.tasks.all"
# 	],
# 	"daily": [
# 		"crm_customizations.tasks.daily"
# 	],
# 	"hourly": [
# 		"crm_customizations.tasks.hourly"
# 	],
# 	"weekly": [
# 		"crm_customizations.tasks.weekly"
# 	],
# 	"monthly": [
# 		"crm_customizations.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "crm_customizations.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "crm_customizations.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
override_doctype_dashboards = {
	"Opportunity": "crm_customizations.crm_customizations.dashboard.opportunity_dashboard.get_opportunity_dashboard_data"
}

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["crm_customizations.utils.before_request"]
# after_request = ["crm_customizations.utils.after_request"]

# Job Events
# ----------
# before_job = ["crm_customizations.utils.before_job"]
# after_job = ["crm_customizations.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"crm_customizations.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


fixtures=[

    {
        "doctype": "Sales Stage", 
        "filters": 
            [["name", "in", 
                [
                    "Proposal Sent",
                    "Proposal Required",
                    "Quotation Submitted"
                ]
            ]]
    },

    {
        "doctype": "Workflow State", 
        "filters": 
            [["name", "in", 
                [
                    "Draft",
                    "Pending Approval",
                    "Signed",
                    "Partially Signed",
                    "Cancelled",
                    "Sent for Signature",
                    "Converted",
                    "Lost (Do Not Contact)",
                    "Contacted",
                    "New",
                    "Qualified",
                    "Engaged",
                    "Contact Lead",
                    "Not Interested",
                    "Interested",
                    "Rejected",
                    "Approved",
                    "Pending"
                ]
            ]]
    },
    {
        "doctype": "Workflow Action Master", 
        "filters": 
            [["name", "in", 
                [
                    "Cancelled",
                    "Complete Sign ",
                    "Partial Sign",
                    "Send Contract",
                    "Mark Signed",
                    "Send Agreement",
                    "Submit",
                    "Mark Engaged",
                    "Convert to Opportunity",
                    "Qualify Lead",
                    "Reject Lead",
                    "Mark Interested",
                    "Contact Lead",
                    "Not Interested",
                    "Interested",
                    "Reject Lead",
                    "Rejected",
                    "Approved",
                    "Pending",
                    "Contacted",
                    "Review",
                    "Reject",
                    "Approve"
                ]
            ]]
    },


    
]

