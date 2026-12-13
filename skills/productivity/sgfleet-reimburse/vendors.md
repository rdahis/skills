# Vendors: where each receipt comes from

*Read by `/sgfleet-reimburse` Step 1. Add a section whenever a new vendor appears.*

Queries run on `receipts_email` from `vehicle.yaml`. Append the date window:
`after:YYYY/MM/DD before:YYYY/MM/DD`.

---

## Exploren (public EV charging)

- **Query:** `from:hello@exploren.com.au subject:"Charging receipt" has:attachment`
- **Tax invoice:** the PDF `receipt-<10 digits>.pdf` attached to the "Charging
  receipt" email. It carries Exploren's ABN, GST at 10%, kWh, site and
  "Payment status: Paid". Receipt id = the 10-digit receipt number.
- **Not a tax invoice:** the separate Stripe email "Your Exploren receipt
  #NNNN-NNNN" from `receipts+...@stripe.com`. It arrives a few seconds earlier,
  has no ABN or GST, and only shows the amount. Use it to cross-check the amount,
  never as proof. Note its number in the ledger `notes` column.
- **Expense type:** Commercial charging.

## Car washes

- Most do not email a receipt. Ask for a photo of the paper tax invoice, which
  must show the ABN and GST.
- **Expense type:** Car wash.
- Add a section here for each car wash that emails receipts.

## Catch-all query

For vendors not yet listed:

```
(charging OR "charge session" OR "car wash" OR carwash OR "tax invoice") (receipt OR invoice) has:attachment
```

Candidates to watch for: Chargefox, Evie Networks, Tesla Supercharger (receipts
in the Tesla app, not email), Ampol AmpCharge, BP Pulse, NRMA.

## Not for this skill

- Accessories, window tint, paint protection and extended warranties are not
  running costs, unless SG Fleet says they are in the package.
- Car order and delivery emails.
