# bd-onboard-researchers

A [Claude Code](https://claude.com/claude-code) skill for [Data Basis](https://basedosdados.org) staff. It gives a cohort of invited researchers (*Pesquisadores Convidados*) two free subscriptions each: the BD Pro organization plan, with 10 seats, and the Chatbot. It then sends each person a welcome email in Portuguese. The emails go out only after you approve the text.

## What it does

- Reads the cohort's researchers and term dates from the Data Basis backend.
- Finds each person's account, or creates one with no usable password, and links it to their Researcher record. Asks you before matching anyone to an account under a different email.
- Creates the Stripe customers, with the `djstripe_subscriber` metadata the webhook needs. It then creates two subscriptions per person: 100% coupon, cancelling on the term end. All of this happens in the Stripe dashboard, in your own Chrome.
- Checks the backend until both subscriptions are attached to every account. Failed webhook deliveries get resent from Stripe Workbench.
- Renders one HTML welcome email per person: how to sign in with Google or set a password, how to add team members, and where to find the plans and the Chatbot. It sends a test copy to you first, and sends to the researchers only after you approve.

## Requirements

- **Claude Code**, with the **Claude-in-Chrome** extension connected.
- A **Data Basis backend admin account**, with credentials in `~/.basedosdados/credentials.json` under key `prod`.
- Access to the Data Basis **Stripe dashboard**. The skill never uses Stripe API keys.
- A **Google Workspace MCP** connector for the account that sends the emails.
- [`uv`](https://docs.astral.sh/uv/).

## Installation

```bash
npx skills@latest add rdahis/skills
```

or copy the folder:

```bash
git clone https://github.com/rdahis/skills.git
cp -r skills/skills/productivity/bd-onboard-researchers ~/.claude/skills/
```

Then fill in `config.yaml`, or run the skill and it will ask for the values on first use.

## Usage

```
/bd-onboard-researchers 2027.1
```

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The workflow |
| `config.yaml` | Sender, Gmail account, Stripe ids, product and coupon names |
| `scripts/` | Backend scripts: roster, accounts, verification, email rendering |
| `templates/email_pt.html` | The welcome email |
| `runs/` | Per-cohort roster with names and emails. Git-ignored |
