# Vayasoft CRM

**A CRM starter kit for service businesses on ERPNext.**

ERPNext already has Leads, Opportunities and Quotations. Vayasoft CRM sets them up
for a services company in one install and adds the two things sales teams ask for
first: a pipeline dashboard and automatic follow-up reminders.

Built on standard Frappe and ERPNext. No core changes, no new doctypes.

![Vayasoft CRM dashboard](docs/screenshots/dashboard.png)

## Features

### 1. Ready-made sales setup
Installed automatically with the app:

| What | Values |
|---|---|
| Lead sources | Website, Social Media, Referral, Email Campaign |
| Sales stages | Prospecting, Qualification, Needs Analysis, Value Proposition, Identifying Decision Makers, Perception Analysis, Proposal/Price Quote, Negotiation/Review |
| Lost reasons (Opportunity and Quotation) | Price too high, Chose a competitor, No budget, Requirement dropped, No response |

### 2. Pipeline dashboard
A **Vayasoft CRM** dashboard with:

| Card | Shows |
|---|---|
| Open Pipeline | Total value of open opportunities |
| Open Deals | Number of open opportunities |
| Won Deals | Total value of submitted Sales Orders |
| Lost Deals | Number of lost quotations |

plus a **Pipeline by Sales Stage** chart of open opportunities.

Open it at `/desk/dashboard-view/Vayasoft CRM`.

Every opportunity carries its value, sales stage, probability and expected closing date:

![Opportunity with value and sales stage](docs/screenshots/opportunity.png)

### 3. Follow-up reminders
Every day, Vayasoft CRM looks for open opportunities (status *Open* or *Replied*)
that have not changed for **7 days** and creates a ToDo for the deal owner:

> Follow up: Mehta Retail Pvt Ltd - no activity for 7 days

The ToDo is linked to the opportunity. A deal that already has an open follow-up
ToDo is skipped, so nobody gets the same reminder twice.

![Follow-up reminder on an idle opportunity](docs/screenshots/followup_reminder.png)

## Requirements

- Frappe Framework v16
- ERPNext v16

## Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench --site your-site.local install-app vayasoft_crm
```

The daily reminder runs through the Frappe scheduler, so make sure it is enabled:

```bash
bench --site your-site.local enable-scheduler
```

## Try the reminder without waiting

Run the job once and treat every open deal as idle:

```bash
bench --site your-site.local execute vayasoft_crm.tasks.create_followup_todos --kwargs "{'idle_days': 0}"
```

It prints the number of ToDos created. Running it again creates none for the same deals.

## Typical sales flow

Lead → Opportunity (items, value, stage, closing date) → Quotation →
Sales Order (customer created automatically) → delivery and billing.
Lost deals are closed with a reason, so they show on the dashboard too.

## Support

Built and maintained by **Vayasoft Technologies**. We build and customise
Frappe and ERPNext apps for businesses. Open an issue in this repository for
bugs or feature requests.

## License

MIT. See [license.txt](license.txt).
