app_name = "er_sales"
app_title = "Er Sales"
app_publisher = "Mannlowe"
app_description = "Er Sales"
app_email = "mrinal.anand@mannlowe.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "er_sales",
# 		"logo": "/assets/er_sales/logo.png",
# 		"title": "Er Sales",
# 		"route": "/er_sales",
# 		"has_permission": "er_sales.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/er_sales/css/er_sales.css"
# app_include_js = "/assets/er_sales/js/er_sales.js"

# include js, css files in header of web template
# web_include_css = "/assets/er_sales/css/er_sales.css"
# web_include_js = "/assets/er_sales/js/er_sales.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "er_sales/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {"Lead" : "public/js/lead.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "er_sales/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "er_sales.utils.jinja_methods",
# 	"filters": "er_sales.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "er_sales.install.before_install"
# after_install = "er_sales.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "er_sales.uninstall.before_uninstall"
# after_uninstall = "er_sales.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "er_sales.utils.before_app_install"
# after_app_install = "er_sales.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "er_sales.utils.before_app_uninstall"
# after_app_uninstall = "er_sales.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "er_sales.notifications.get_notification_config"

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

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}

	"Lead": {
        "after_insert": "er_sales.public.python.lead.after_insert"
    },
    "Site Visit Form": {
        "before_save": "er_sales.public.python.site_visit_form.before_save"
    },
}

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"er_sales.tasks.all"
# 	],
# 	"daily": [
# 		"er_sales.tasks.daily"
# 	],
# 	"hourly": [
# 		"er_sales.tasks.hourly"
# 	],
# 	"weekly": [
# 		"er_sales.tasks.weekly"
# 	],
# 	"monthly": [
# 		"er_sales.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "er_sales.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "er_sales.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "er_sales.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "er_sales.task.get_dashboard_data"
# }

# Override DocType Classes
# ------------------------------
override_doctype_class = {
	"Lead": "er_sales.public.python.lead.LeadOverride"
}

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["er_sales.utils.before_request"]
# after_request = ["er_sales.utils.after_request"]

# Job Events
# ----------
# before_job = ["er_sales.utils.before_job"]
# after_job = ["er_sales.utils.after_job"]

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
# 	"er_sales.auth.validate"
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

fixtures = [
    {"dt": "Custom Field", "filters": [["module", "in", ("ER Sales")]]},

    # { "dt": "Property Setter", "filters": [["module", "in", ("ER Sales")]],}
]
