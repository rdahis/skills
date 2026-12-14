"""Render one HTML email per roster entry from templates/email_pt.html.

Usage: python render_emails.py <roster.json> <cohort> <sign-off first name> > emails.json
Output: JSON list of {name, to, cc, subject, body} with body as HTML.
"to" is the contact email; the account email goes in cc when it differs
(an account the person already had, e.g. a personal Gmail).
A roster entry is "new" (account created by create_accounts.py) unless it has
"existing_account"; existing accounts get a forgot-password line instead of
"a conta foi criada sem uma senha".
"""
import json, sys, pathlib
roster = json.loads(pathlib.Path(sys.argv[1]).read_text())
cohort, signoff = sys.argv[2], sys.argv[3]
tpl = (pathlib.Path(__file__).parent.parent / "templates" / "email_pt.html").read_text().strip()
SUBJECT = "Base dos Dados: seu acesso à BD Pro e ao Chatbot"
RECOVERY = '<a href="https://basedosdados.org/user/password-recovery">https://basedosdados.org/user/password-recovery</a>'
out = []
for p in roster:
    acct = p["email"]
    contact = p.get("contact_email") or acct
    link = f'<a href="mailto:{acct}">{acct}</a>'
    nota = ""
    if contact.lower() != acct.lower():
        nota = f" Usamos a conta que você já tinha na plataforma, e não o endereço {contact}."
    if p.get("existing_account"):
        senha = (f"Com senha: use a senha que você já tem. Se não lembrar, em {RECOVERY}, informe {link} "
                 'e clique em "Enviar e-mail de redefinição". O link que chegar permite criar uma nova senha.')
    else:
        senha = (f"A conta foi criada sem uma senha. Em {RECOVERY}, informe {link} "
                 'e clique em "Enviar e-mail de redefinição". O link que chegar permite criar sua senha.')
    body = tpl.format(primeiro_nome=p["first"], cohort=cohort, email_link=link, nota_conta=nota, senha=senha,
                     assinatura=signoff)
    out.append({"name": p["name"], "to": contact, "cc": acct if nota else None, "subject": SUBJECT, "body": body})
print(json.dumps(out, indent=1, ensure_ascii=False))
