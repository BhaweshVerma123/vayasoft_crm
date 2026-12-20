app_name = "vayasoft_crm"
app_title = "Vayasoft CRM"
app_publisher = "Vayasoft Technologies"
app_description = "CRM starter kit for service businesses on ERPNext: lead sources, sales stages, lost reasons, pipeline dashboard and follow-up reminders"
app_email = "bhawesh.verma@vayasoft.com"
app_license = "mit"

# This app works on top of ERPNext's CRM and Selling modules
required_apps = ["erpnext"]

# ------------------------------------------------------------------
# Fixtures: CRM setup shipped with the app
# Installed automatically on any site that installs vayasoft_crm
# ------------------------------------------------------------------
fixtures = [
    {
        "dt": "UTM Source",
        "filters": [["name", "in", ["Website", "Social Media", "Referral", "Email Campaign"]]],
    },
    {"dt": "Opportunity Lost Reason"},
    {"dt": "Quotation Lost Reason"},
    {"dt": "Sales Stage"},
]

# ------------------------------------------------------------------
# Scheduled Tasks: daily follow-up ToDos for idle open opportunities
# ------------------------------------------------------------------
scheduler_events = {
    "daily": [
        "vayasoft_crm.tasks.create_followup_todos",
    ],
}
