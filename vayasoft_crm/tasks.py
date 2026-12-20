"""Scheduled jobs for Vayasoft CRM.

Every morning, find open opportunities that nobody has touched for a while
and give the deal owner a ToDo to follow up, so no deal goes quiet unnoticed.
"""

import frappe
from frappe import _
from frappe.utils import add_days, date_diff, getdate, now_datetime, today

# Days without any change before a deal counts as idle.
DEFAULT_IDLE_DAYS = 7
OPEN_STATUSES = ("Open", "Replied")


def create_followup_todos(idle_days=None):
	"""Create one follow-up ToDo per idle open opportunity.

	Skips deals that already have an open follow-up ToDo, so it is safe to run
	every day. Returns the number of ToDos created.
	"""
	idle_days = int(idle_days if idle_days is not None else DEFAULT_IDLE_DAYS)
	cutoff = add_days(now_datetime(), -idle_days)

	deals = frappe.get_all(
		"Opportunity",
		filters={"status": ["in", OPEN_STATUSES], "modified": ["<=", cutoff]},
		fields=["name", "title", "customer_name", "opportunity_owner", "owner", "modified"],
	)

	created = 0
	for deal in deals:
		if _has_open_followup(deal.name):
			continue

		assignee = deal.opportunity_owner or deal.owner
		days_quiet = date_diff(getdate(today()), getdate(deal.modified))
		party = deal.title or deal.customer_name or deal.name

		frappe.get_doc(
			{
				"doctype": "ToDo",
				"allocated_to": assignee,
				"reference_type": "Opportunity",
				"reference_name": deal.name,
				"date": today(),
				"priority": "Medium",
				"description": _("Follow up: {0} - no activity for {1} days").format(party, days_quiet),
			}
		).insert(ignore_permissions=True)
		created += 1

	return created


def _has_open_followup(opportunity):
	return frappe.db.exists(
		"ToDo",
		{
			"reference_type": "Opportunity",
			"reference_name": opportunity,
			"status": "Open",
			"description": ["like", "Follow up:%"],
		},
	)
