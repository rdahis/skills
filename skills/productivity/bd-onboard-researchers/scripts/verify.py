"""Check that every roster account has both internal subscriptions attached.

Usage: python verify.py <roster.json> <YYYY-MM-DD term end>
Exit code 1 if any account is missing a subscription. Lists what is missing,
so you know which Stripe webhook deliveries to resend.
"""
import json, sys, pathlib, requests
BASE = "https://backend.basedosdados.org/graphql"
roster = json.loads(pathlib.Path(sys.argv[1]).read_text()); term_end = sys.argv[2]
creds = json.loads((pathlib.Path.home() / ".basedosdados/credentials.json").read_text())["prod"]
tok = requests.post(BASE, json={"query": "mutation($e:String!,$p:String!){ tokenAuth(email:$e,password:$p){ token } }",
                                "variables": {"e": creds["email"], "p": creds["password"]}}, timeout=30).json()["data"]["tokenAuth"]["token"]
Q = """query($e:String){ allAccount(email_Icontains:$e){ edges { node { email hasChatbotAccess isSubscriber
  internalSubscription { edges { node { isActive stripeSubscription stripeSubscriptionStatus stripeSubscriptionSlots canceledAt } } } } } } }"""
bad = 0
for p in roster:
    r = requests.post(BASE, json={"query": Q, "variables": {"e": p["email"]}}, headers={"Authorization": f"Bearer {tok}"}, timeout=60).json()
    nodes = [e["node"] for e in r["data"]["allAccount"]["edges"] if e["node"]["email"].lower() == p["email"].lower()]
    if not nodes:
        print(f"MISSING ACCOUNT  {p['email']}"); bad += 1; continue
    n = nodes[0]
    subs = {s["node"]["stripeSubscription"]: s["node"] for s in n["internalSubscription"]["edges"] if s["node"]["isActive"]}
    problems = []
    for code in ("bd_pro_empresas", "chatbot"):
        s = subs.get(code)
        if not s:
            problems.append(f"no {code}")
        elif not (s["canceledAt"] or "").startswith(term_end):
            problems.append(f"{code} cancels {s['canceledAt']}")
    if not n["hasChatbotAccess"]:
        problems.append("hasChatbotAccess=False")
    p["subs"] = {c: ("ok" if c in subs else "missing") for c in ("bd_pro_empresas", "chatbot")}
    print(f"{'OK  ' if not problems else 'FAIL'} {p['email']:35s} {', '.join(problems)}")
    bad += bool(problems)
pathlib.Path(sys.argv[1]).write_text(json.dumps(roster, indent=1, ensure_ascii=False))
sys.exit(1 if bad else 0)
