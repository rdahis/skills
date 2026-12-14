---
name: bd-onboard-researchers
description: Give a cohort of Data Basis (Base dos Dados) invited researchers their BD Pro organization plan (10 seats) and Chatbot BD subscriptions. Fetches the cohort from the Data Basis backend, finds or creates each person's account and links it to their Researcher record, creates the Stripe customers and two free subscriptions per person (100% coupon, cancel at term end) in the Stripe dashboard via Claude in Chrome, resends failed webhooks until the backend shows both subscriptions, and emails each person a Portuguese welcome message. Never sends email without the user's approval. Use when the user says "onboard the invited researchers", "set up BD Pro for cohort X", "give the new pesquisadores convidados access", or similar.
argument-hint: "<cohort, e.g. 2027.1>"
---

# Onboard invited researchers (Data Basis)

*Turns a cohort of invited researchers into working BD Pro and Chatbot accounts, plus a welcome email for each person.*

Every invited researcher gets two subscriptions:
- one for the organization plan, so they can manage their own team of RAs and students;
- one for the Chatbot.

Each is free and ends on the last day of the researcher's term. The steps are ordered: do not start one until the previous one checks out.

## Requirements

- **Admin account.** A Data Basis backend admin account with credentials in `~/.basedosdados/credentials.json`, under key `prod` (`email`, `password`). Never print them.
- **Stripe.** Dashboard access to the Data Basis Stripe account, through Claude in Chrome. Never look for or use Stripe API keys. Everything in Stripe happens in the dashboard, where the user can see it.
- **Gmail.** A Google Workspace MCP server signed in to the account that sends the emails.
- **Tools.** `uv`, which provides Python and `requests` for the scripts.

## Config

Read `config.yaml` in this skill folder first. If any field still holds a `<placeholder>`, run first-time setup before anything else.

| Key | What it is |
|---|---|
| `sender_name`, `sender_first_name`, `sender_email` | Who the welcome emails come from and how they are signed |
| `send_account`, `send_mcp` | The Google account the MCP server is signed in to, and that server's tool prefix |
| `stripe_account` | The `acct_...` id in the dashboard URL |
| `stripe_webhook_endpoint` | The `we_...` id of the backend webhook endpoint |
| `product_org`, `product_chatbot`, `coupon` | Stripe product names and the 100% coupon |

**First-time setup.** Ask the user for each value, then write them to `config.yaml`.
- `stripe_account`: in any dashboard URL after `dashboard.stripe.com/`.
- `stripe_webhook_endpoint`: under Workbench → Webhooks. Pick the endpoint for `https://backend.basedosdados.org/payment/webhook/`.
- `sender_email` may differ from `send_account`. In that case it must be a verified Gmail "Send mail as" alias of `send_account`. The test email in step 6 checks this.

## Files

- `scripts/`. Run each script from this folder with `uv run --quiet --with requests python scripts/<script> ...`:
  - `fetch_roster.py`: cohort to roster;
  - `create_accounts.py`: find or create accounts;
  - `verify.py`: check the backend subscriptions;
  - `render_emails.py`: render the emails;
  - `bd_gql.py`: run any GraphQL query, authenticated.
- `runs/<cohort>-roster.json` is the roster of record. Every script reads and updates it. `runs/` is git-ignored because it holds names and emails.
- `templates/email_pt.html` is the welcome email.

## 1. Roster

```bash
uv run --quiet --with requests python scripts/fetch_roster.py <cohort> runs/<cohort>-roster.json
```

This prints each researcher, their email, any linked account and the term dates (`startAt`/`endAt`). Show the list to the user.

Some researchers have no linked account but may already have one under another email. Before creating anything, ask the user to decide on each of them. Search with `allAccount(email_Icontains: <surname or local part>)` through `scripts/bd_gql.py`.
- **Existing account under another address** (often a personal Gmail): set `email` in the roster to the account email, and keep the institutional address as `contact_email`.
- **Similar-looking address:** never assume it belongs to the person. Ask.

## 2. Accounts

```bash
uv run --quiet --with requests python scripts/create_accounts.py runs/<cohort>-roster.json --dry-run
uv run --quiet --with requests python scripts/create_accounts.py runs/<cohort>-roster.json
```

The script does three things:

1. It finds the account by exact email and marks it `existing_account`.
2. If there is none, it creates one: active, profile "2", with a random 48-byte password that is never stored or shown, so the account has no usable password.
3. It links `Researcher.account`.

No password ever goes by email. People set one through "Esqueceu a senha?" or sign in with Google.

Gotchas:
- `profile` must be the string `"2"`.
- There is no `email_Iexact`. Use `email_Icontains`, then match exactly in Python.

## 3. Stripe customers

Create a customer for each person who has none. Search the email in Customers first, and reuse any existing customer.

1. Customers → Create customer. Fill Name and Email through `find` refs, not coordinates. Coordinate clicks once left a customer with no name or email.
2. Description: `Pesquisador Convidado BD <cohort>`.
3. **Metadata `djstripe_subscriber` = `<account_id>`.** Without it the webhook cannot attach the subscription to the account.
4. After saving, zoom on the Metadata panel to confirm the value. Record `stripe_customer` in the roster.

## 4. Subscriptions (two per person, separate)

Each person gets two separate subscriptions, never one subscription with two items. The backend keeps one chatbot subscription and one non-chatbot subscription per account.

| Config key | Product | Price (Dec 2026) |
|---|---|---|
| `product_org` | Organization plan | Annual price (BRL 3,700/year), product metadata `bd_pro_empresas`, 10 seats |
| `product_chatbot` | Chatbot | Annual price (BRL 326/year) |

Do not pick "Chatbot BD Empresas". That is the team chatbot product, not in use as of Dec 2026.

Shared settings for both subscriptions:
- **Coupon:** `coupon` (100% off forever). The dashboard form takes coupons, not promotion codes, so a cohort promo code's redemption count will not move.
- **Duration:** from today to the term end. The subscription cancels at the term end.
- **Payment:** leave "Automatically charge". The first invoice is BRL 0.00 and the subscription goes active.

Recipe, in the 1512x802 screenshot frame. This worked for 18 subscriptions in Dec 2026; re-check the coordinates if the dashboard layout changes.

1. Navigate to `https://dashboard.stripe.com/<stripe_account>/subscriptions?status=active&listId=active&create=subscription` and wait 6s.
2. Click (592,137) and type the email. Wait 3s, then zoom to check there is exactly one matching customer. Click (500,201), the second row; the first is "+ Add email". Wait 2s.
3. Type the product name and wait 2s.
   - **Organization plan:** scroll down 1 tick at (590,620), then click (380,626).
   - **Chatbot:** click (375,582).
4. Add the coupon:
   1. Click Add coupon (631,534).
   2. Open the dropdown (670,380).
   3. Pick the coupon (630,450).
   4. Click Submit (939,479).
5. Set the duration:
   1. Click Duration (458,317).
   2. Click next-month (298,363) once per month from the current month to the term-end month, with 0.4s waits.
   3. Zoom [40,340,320,380] to read the month header. Fix it with previous (63,363) if needed.
   4. Click the day. The grid position depends on the weekday, so zoom the grid first.
6. Zoom [258,60,1512,680] and check the form before creating anything:
   - the customer;
   - the product and price;
   - the coupon at 100% off forever;
   - the date range;
   - "Amount due: BRL 0.00".

   Only then click Create subscription (851,726).

Batch steps 1–6 in one `browser_batch`, with the zooms inside. Review every zoom before the Create click of the next batch.

## 5. Webhooks and verification

```bash
uv run --quiet --with requests python scripts/verify.py runs/<cohort>-roster.json <YYYY-MM-DD term end>
```

**Known issue.** The backend often returns 500 on the first delivery of `customer.subscription.created`; in Dec 2026, several of 18 failed this way. Stripe retries on its own after about 30–60 min.

To skip the wait:
1. Open `https://dashboard.stripe.com/<stripe_account>/workbench/webhooks/<stripe_webhook_endpoint>/events`.
2. Filter Status → Failed/Pending → Apply.
3. Open each failed `customer.subscription.created` from this run and click Resend (1432,266).
4. Re-run `verify.py`.

Resending is safe: the handler reuses an existing internal Subscription.

The run is done when every line prints `OK`:
- both subscriptions are active;
- `canceledAt` is on the term end;
- `hasChatbotAccess` is True.

## 6. Emails (never send unasked)

```bash
python3 scripts/render_emails.py runs/<cohort>-roster.json <cohort> "<sender_first_name>" > runs/<cohort>-emails.json
```

The script renders `templates/email_pt.html` once per person, as HTML, with bold section headings and linked URLs and emails.

**Recipients.**
- `to` is the contact email.
- The account email goes in `cc` when the two differ.

**Password line.**
- Accounts marked `existing_account` get "use your current password, or reset it".
- New accounts get "a conta foi criada sem uma senha".

**Sending.** Use `<send_mcp>send_gmail_message` with these parameters:

| Parameter | Value |
|---|---|
| `user_google_email` | `send_account` |
| `from_email` | `sender_email` |
| `from_name` | `sender_name` |
| `body_format` | `html` |

1. **Review.** Show the user the rendered text for one person.
   - To edit it, create a draft they can change.
   - Read the edited draft's HTML from the open Gmail compose box with Claude in Chrome: `div[contenteditable=true][role=textbox]`, attributes stripped. The Gmail tools return only plain text, which loses the bold headings and links.
   - Fold the edits into `templates/email_pt.html`.
2. **Test.** Before sending to researchers, send one `[TESTE]` copy to `sender_email`. Check that From shows `sender_email` with no "via" tag, and how the email looks.
3. **Send.** Send only after the user approves, one email per person. Report each recipient and the Gmail message id, and record `welcome_email_sent` in the roster.

The template's claims match the site as of Dec 2026:
- Login is at `/user/login`. "Continuar com o Google" links by exact email match; any other Google address creates a new, empty account.
- "Esqueceu a senha?" goes to `/user/password-recovery`, whose button is "Enviar e-mail de redefinição".
- The Acessos tab has an "Adicionar usuário" button. A member must already have an account and no other active BD Pro subscription. The admin uses one of the 10 seats, so 9 members can be added.
- The chatbot is at `/chatbot`.

If any of these change, update the template.

## 7. Wrap-up

Report the following to the user:

| Item | What to report |
|---|---|
| Accounts | Created vs reused |
| Subscriptions | Created, and any webhook resends |
| Promo code | Its counter did not move, if one was planned |
| Start date | Subscriptions start the day they are created, not at the term start |
| Emails | Drafted or sent |

Close the Chrome tabs used.
