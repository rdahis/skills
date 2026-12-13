---
name: sgfleet-reimburse
description: Claim novated-lease running costs from SG Fleet (Australia) through the mySG portal, via the Claude-in-Chrome browser extension. Finds new receipts in Gmail (public EV charging such as Exploren, car washes, servicing, tyres), files them in a local folder, checks them against a ledger so nothing is claimed twice, fills the mySG "Request reimbursement" form with one expense per receipt, and submits once the review page matches the ledger (or stops at the review page if auto-submit is off). Use when the user says "claim my charging", "submit the car wash receipt", "SG Fleet reimbursement", "novated lease claim", or "reimburse the car expenses", and for the weekly scheduled run.
argument-hint: "[charging|carwash|all] [from:YYYY-MM-DD] [to:YYYY-MM-DD] [file:<path>] [scheduled]"
---

# SG Fleet reimbursement

*Turns novated-lease receipts into a submitted mySG reimbursement request.*

Most claims are small and frequent: a few dollars of public EV charging, a car
wash. The cost is in the clicks, not the thinking. This skill batches every
unclaimed receipt into one request and keeps a ledger, because the portal itself
does not stop a receipt being claimed twice.

---

## Config

All personal values live in `vehicle.yaml` in this skill folder. Read it first.
If any field still holds a `<placeholder>`, run first-time setup (below) before
anything else.

| Key | What it is |
|---|---|
| `portal_url` | mySG home page, normally `https://mysg.sgfleet.com/` |
| `vehicle_id` | the UUID in the mySG vehicle URL |
| `rego`, `vehicle` | how the package card names the car |
| `lease_start` | delivery date. Nothing earlier is claimable |
| `data_root` | folder holding `receipts/` and `ledger.csv` |
| `receipts_email`, `receipts_mcp` | Gmail account that receives receipts, and its MCP tool prefix |
| `bank_last_digits` | last digits of the payout account as mySG shows them. Used only to detect a change |
| `auto_submit` | `true`: tick the declaration and submit when the checks pass. `false`: stop at the review page |

**First-time setup.** Ask the user for the values, with these hints:
`vehicle_id` and `rego` appear after signing in to mySG and opening the package
(the URL is `/vehicles/<vehicle_id>`). `bank_last_digits` is on the reimbursement
form's "Bank account details" panel. Default `auto_submit` to `false` unless the
user asks otherwise. Create `data_root/receipts/` and a `ledger.csv` with the
header in Step 3. Write the values to `vehicle.yaml`.

---

## Hard rules

1. **Submit only when everything checks out.** With `auto_submit: true`, tick the
   page 2 declaration and click Submit, but only after checking that the review
   page lists exactly the ledger rows being claimed, with the same amounts and
   total, and that nothing is under "Needs you". If anything differs or is
   flagged, stop on the review page and ask. With `auto_submit: false`, always
   stop on the review page.
2. **Home charging is never submitted unattended.** Its 7-point declaration
   (Step 5) rests on odometer readings and an electricity account only the user
   can vouch for. Fill it, then stop and ask. Name every declaration ticked in the
   report.
3. **Never invent an amount, date or GST figure.** Read it from the tax invoice.
   If it is unreadable, stop and ask.
4. **One receipt is claimed once.** Check the ledger on the receipt number before
   adding it (Step 3). The ledger is the only record of what was claimed.
5. **A tax invoice is mandatory.** SG Fleet rejects claims without one. A payment
   notification (Stripe, bank, Apple Pay) is not a tax invoice. See `vendors.md`.
6. **Login is the user's.** If the SG Fleet login page appears (`id.sgfleet.com`),
   ask the user to sign in in the Chrome tab and wait. Never type credentials.
7. **Never touch the bank account details.** If the account shown does not end in
   `bank_last_digits`, report it and stop.

---

## Fixed facts

| Item | Value |
|---|---|
| SG Fleet novated service | novatedservice@sgfleet.com, 1300 138 235 |
| Review time | within 3 business days. Approval comes by email |
| Payout | about 5 business days after approval |
| Help | https://www.sgfleet.com/au/mysg-portal/reimbursements |

---

## Arguments

- `charging`, `carwash` or `all` (default `all`): which expense types to look for.
- `from:` / `to:`: receipt date window. Default: from the latest receipt date in
  the ledger with status `submitted` or `paid` (else `lease_start`), to today.
- `file:<path>`: claim one receipt already on disk (e.g. a car wash photo).
- `scheduled`: unattended run. See "Scheduled runs".

---

## Step 1: Find candidate receipts

Read `vendors.md`. It holds one Gmail query per vendor and says which email
carries the tax invoice.

Run each vendor query on `receipts_email`, restricted to the window
(`after:YYYY/MM/DD before:YYYY/MM/DD`). Also run the catch-all query in
`vendors.md` for vendors not yet listed. Most car washes do not email a receipt.
In an interactive run, ask the user for a photo of the paper tax invoice.

## Step 2: Download, read, file

Download each tax-invoice attachment with the Gmail connector (with the Google
Workspace MCP: `get_gmail_attachment_content`, which saves to
`~/.workspace-mcp/attachments/`). Copy it, never move it, to
`data_root/receipts/` as:

```
YYYY-MM-DD_<vendor>_<receipt-no>.pdf      e.g. 2026-12-03_exploren_0000123456.pdf
```

Read each PDF with `pdftotext -layout`. Extract: receipt number, date, supplier
ABN, amount including GST, GST, payment status. A receipt without an ABN, a GST
line or "Paid" is not claimable as-is. List it under "Needs you".

## Step 3: Check the ledger

`data_root/ledger.csv` columns:

```
receipt_id,date,vendor,expense_type,amount_incl_gst,gst,file,gmail_account,gmail_message_id,status,submitted_on,sg_reference,notes
```

`status` is one of `pending` (filed, not yet in a request), `filled` (in a mySG
form not yet submitted), `submitted`, `paid`, `rejected`.

- A receipt_id already present with any status other than `pending` is skipped
  and reported as "already claimed".
- New receipts are appended as `pending`.

**Home vs commercial charging conflict.** The Home charging declaration states
that no commercial charging was claimed for the same period. Before claiming
commercial charging, check the ledger for any `Home charging` row whose odometer
period overlaps the receipt date. If one exists, stop and ask. Do the same in
reverse.

If there is nothing to claim, report that and end. Do not open the portal.

## Step 4: Open the form

Load the Claude-in-Chrome tools in one ToolSearch call (`tabs_context_mcp`,
`navigate`, `computer`, `read_page`, `find`, `get_page_text`, `file_upload`,
`browser_batch`, `tabs_close_mcp`).

**Deep links return a bare "Not Found".** The portal is a single-page app and
its server does not serve inner routes. Always open `portal_url`, which lands on
`/dashboard`, then click **Submit a reimbursement** on the package card for
`rego`. The form is at `/vehicles/<vehicle_id>/reimbursement/new`.

Read the balance from the dashboard ("Your balance is"). If the batch total
exceeds it, say so: SG Fleet queues the request until the balance covers it.

## Step 5: Fill one expense per receipt

The form has two pages. Page 1, "Add Details", holds numbered expense cards
(01, 02, ...). Page 2, "Review & submit", is the summary and declaration. Each
card has three accordions:

1. **Expense type**: radio tiles for the services in the package. Use `find` on
   the tile name and click it.

   | Tile | Use for |
   |---|---|
   | Commercial charging | Exploren, Chargefox, Evie, Tesla Supercharger, any public charger |
   | Car wash | car washes, detailing |
   | Service & maintenance | servicing outside the SG Fleet network |
   | Tyres | tyres |
   | Fuel | petrol or diesel bought without the fuel card |
   | Registration, CTP insurance | renewals SG Fleet did not pay directly |
   | Home charging | odometer method, no receipt upload (see below) |

2. **Expense proof**: click nothing. Find the hidden `file-input` with
   `find("file input for attaching proof")` and pass the receipt path to
   `file_upload`. Up to 10 files per card, 30 MB total, PDF/JPG/PNG/HEIC and
   Office formats. **The upload tool only reads files inside the session's
   working directory.** It refuses `data_root` if that lies outside it, and
   `~/.workspace-mcp/`. Copy the receipts into `./sgfleet-upload/` in the working
   directory, upload from there, and delete that folder once the form is filled.
3. **Expense amount**: one field, "Amount (incl. GST)". There is no date or
   description field. Click it, type the amount exactly as on the invoice
   (e.g. `20.74`), then press Tab.

A new card's `file-input` gets a new ref, so run `find` again after **New
expense**. A `find` straight after an upload can still report the amount field
as disabled. Scroll and take a screenshot rather than trusting it.

Click **New expense** to add the next card, then repeat. Click **Next** after
the last card.

**Page 2, "Review & submit"** lists each expense and the total, with an **Edit**
button back to page 1. Below is a 6-point declaration (bank details current,
receipts are valid personal expenses under the ATO guidelines, authority to
reimburse from the lease, liability to repay anything not properly claimable,
insurance stamp duty basis, registration details accurate), then the checkbox
"I declare the above information is correct." and **Submit**. Submit stays
disabled until the box is ticked. Apply Hard rule 1. If it passes, click the
checkbox (`find` it, click its ref), run `find` again so Submit is enabled, and
click **Submit**.

**Confirmation page** ("Thank you! Your reimbursement request has been
successfully submitted.") lists one reference per expense (e.g. `REFAB12CD3`),
in card order, plus the submission date and time. Read it with `get_page_text`.

**Home charging** is a different form with no upload. It takes start date, end
date, start and end odometer readings in km, and computes the amount under the
ATO practical compliance guideline for EV home charging. Readings must fall
within one FBT year (1 April to 31 March). It ends with a 7-point declaration,
including that no commercial charging was claimed for the period and that the
electricity account is in the user's name at the car's registered address. Ask
the user for the odometer readings. Never estimate them.

After submitting, set each row to `submitted` with `submitted_on` and its
`sg_reference`. If the run stopped on the review page, set the rows to `filled`.

**Delete the local receipt files once submitted.** Only after the confirmation
page shows a reference for every expense and the ledger rows are saved as
`submitted`, delete those rows' files in `data_root/receipts/`, their downloaded
copies in `~/.workspace-mcp/attachments/`, and `./sgfleet-upload/`. The originals
stay in Gmail, and the ledger keeps `gmail_message_id` to fetch them again. Set
each row's `notes` to end with `file deleted YYYY-MM-DD`. Never delete a file
whose row is `pending` or `filled`, or the ledger itself.

If the deletion is refused (a permission prompt is declined or a tool blocks
it), do not retry another way. Put the exact commands in the report, one fenced
`bash` block per file, with full absolute paths in double quotes:

```bash
rm "/full/path/to/receipts/2026-12-03_exploren_0000123456.pdf"
```

## Step 6: Report

```
mySG reimbursement submitted <date time>.

| Date | Vendor | Type | Amount | Receipt | SG ref |
|---|---|---|---|---|---|
Total: A$X.XX  ·  Balance before: A$Y.YY
Declaration ticked: page 2, 6 points

Local files deleted: N  (or: "Deletion blocked, run these:" + one bash block per file)

Skipped (already claimed): ...
Needs you: unreadable receipts, missing tax invoices, anything that stopped the run.
```

Close the Chrome tab after a successful submit.

## Step 7: Learn

Append anything new before finishing: a new vendor and its query to
`vendors.md`, a form quirk to "Portal notes" below.

---

## Scheduled runs

With `scheduled`, nobody is watching. Change three things:

1. **Never wait.** If the login page appears, Chrome is not connected, or an
   upload is refused, stop and report what blocked the run. Leave new receipts
   `pending` for the next run. A blocked file deletion is not a stop: finish the
   run and put the `rm` commands in the report.
2. **Skip what needs a person.** Car washes without an emailed receipt and Home
   charging are listed under "Needs you", not attempted.
3. **Quiet when idle.** If Step 3 finds nothing new, end with one line saying so.

---

## Portal notes

- Deep links 404. The dashboard always loads at the portal root.
- Selecting a tile reveals Expense proof. Expense amount stays disabled until a
  file is attached. **New expense** and **Next** stay disabled until the card is
  complete.
- Claude-in-Chrome `file_upload` can be blocked by Claude Code's auto-mode
  permission check. Uploading from the session working directory worked once the
  user approved it. If it is blocked, ask the user to approve or to attach the
  file with the Attach proof button.
- The form is 2 pages: Add Details, then Review & submit.

## Failure handling

- Login page: ask the user to sign in, wait, reload the portal root.
- "Your balance is low" banner: informational. Continue and report the shortfall.
- Upload refused: see Portal notes. Do not retry through another tool.
- Form layout differs from this file: stop, screenshot, describe the
  difference, update "Portal notes".
