# sgfleet-reimburse

A [Claude Code](https://claude.com/claude-code) skill that claims novated-lease running costs from **SG Fleet** (Australia). It finds charging and car wash receipts in Gmail, files them with a ledger so nothing is claimed twice, and fills the mySG "Request reimbursement" form in your own Chrome. It submits only when the review page matches the ledger, and only if you turn `auto_submit` on.

## What it does

- Searches Gmail for tax invoices from known vendors (Exploren EV charging out of the box, more in `vendors.md`).
- Downloads each PDF, reads the receipt number, amount and GST, and files it as `YYYY-MM-DD_<vendor>_<receipt>.pdf`.
- Checks a local `ledger.csv` so a receipt is never claimed twice, and blocks overlapping home and public charging claims.
- Opens mySG, adds one expense card per receipt, uploads the invoice, enters the amount incl. GST.
- With `auto_submit: true`, ticks the declaration and submits when everything matches. Otherwise stops on the review page.
- Records SG Fleet's reference numbers in the ledger and deletes the local receipt copies (Gmail keeps the originals). If deletion is blocked, it prints the `rm` commands.
- Hands off to you for login. It never types credentials and never edits bank details.

## Requirements

- **Claude Code** with the **Claude-in-Chrome** extension connected.
- A **Gmail** connector that can search mail and download attachments (built against the Google Workspace MCP).
- `pdftotext` (poppler) on your PATH.
- An SG Fleet novated lease with a mySG login.

## Installation

```bash
npx skills@latest add rdahis/skills
```

or copy the folder:

```bash
git clone https://github.com/rdahis/skills.git
cp -r skills/skills/productivity/sgfleet-reimburse ~/.claude/skills/
```

Then fill in `vehicle.yaml`, or just run the skill and it will ask for the values on first use.

## Usage

```
/sgfleet-reimburse              # all new receipts
/sgfleet-reimburse charging     # charging only
/sgfleet-reimburse file:~/Downloads/carwash.jpg
/sgfleet-reimburse scheduled    # unattended, e.g. from a weekly scheduled task
```

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow |
| `vehicle.yaml` | Your portal, vehicle, Gmail account and submit preference |
| `vendors.md` | Gmail query per vendor and which email holds the tax invoice |
