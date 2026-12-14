"""Fetch the invited researchers of one cohort into a roster JSON.

Usage: python fetch_roster.py <cohort> <roster.json>
Keeps fields already in an existing roster (account_id, stripe_customer, subs, notes),
so it can be re-run safely.
"""
import json, sys, pathlib, requests
BASE = "https://backend.basedosdados.org/graphql"
cohort, out = sys.argv[1], pathlib.Path(sys.argv[2])
Q = """query($c:String){ allInvitedresearcherterm(first:100, cohort:$c) { edges { node {
  startAt endAt researcher { _id name email account { id email } } } } } }"""
creds = json.loads((pathlib.Path.home() / ".basedosdados/credentials.json").read_text())["prod"]
tok = requests.post(BASE, json={"query": "mutation($e:String!,$p:String!){ tokenAuth(email:$e,password:$p){ token } }",
                                "variables": {"e": creds["email"], "p": creds["password"]}}, timeout=30).json()["data"]["tokenAuth"]["token"]
r = requests.post(BASE, json={"query": Q, "variables": {"c": cohort}}, headers={"Authorization": f"Bearer {tok}"}, timeout=60).json()
if r.get("errors"):
    sys.exit(json.dumps(r["errors"], indent=1))
old = {p["researcher"]: p for p in json.loads(out.read_text())} if out.exists() else {}
roster = []
for e in r["data"]["allInvitedresearcherterm"]["edges"]:
    n = e["node"]; res = n["researcher"]
    first, _, last = (res["name"] or "").partition(" ")
    p = {"name": res["name"], "first": first, "last": last, "researcher": res["_id"],
         "email": res["email"], "contact_email": res["email"],
         "term_start": n["startAt"], "term_end": n["endAt"]}
    if res.get("account"):
        p["account_id"] = res["account"]["id"].split(":")[-1]; p["email"] = res["account"]["email"]
    p.update({k: v for k, v in old.get(res["_id"], {}).items() if k not in ("name", "researcher", "term_start", "term_end")})
    roster.append(p)
out.write_text(json.dumps(roster, indent=1, ensure_ascii=False))
print(f"{len(roster)} researchers in cohort {cohort} -> {out}")
for p in roster:
    print(f"  {p['name']:30s} {p['email']:35s} account={p.get('account_id','-')} term={p['term_start']}..{p['term_end']}")
