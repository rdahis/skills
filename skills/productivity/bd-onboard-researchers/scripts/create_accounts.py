"""Create DB accounts for roster entries without one; link Researcher.account.

The password sent is a random 48-byte value that is never stored or shown:
it only fills the required field, like the admin form's fallback. Users set
their own password through the reset flow or sign in with Google.
"""
import json, sys, pathlib, secrets, requests
BASE = "https://backend.basedosdados.org/graphql"
creds = json.loads((pathlib.Path.home() / ".basedosdados/credentials.json").read_text())["prod"]
tok = requests.post(BASE, json={"query": "mutation($e:String!,$p:String!){ tokenAuth(email:$e,password:$p){ token } }",
                                "variables": {"e": creds["email"], "p": creds["password"]}}, timeout=30).json()["data"]["tokenAuth"]["token"]
H = {"Authorization": f"Bearer {tok}"}
def gql(q, v):
    return requests.post(BASE, json={"query": q, "variables": v}, headers=H, timeout=60).json()

roster_path = pathlib.Path(sys.argv[1])
dry = "--dry-run" in sys.argv
roster = json.loads(roster_path.read_text())
LOOKUP = "query($e:String){ allAccount(email_Icontains:$e, first:20){ edges { node { id email } } } }"
CREATE = """mutation($i:CreateUpdateAccountInput!){ CreateUpdateAccount(input:$i){ account { id email } errors { field messages } } }"""
LINK = """mutation($i:CreateUpdateResearcherInput!){ CreateUpdateResearcher(input:$i){ researcher { id account { id } } errors { field messages } } }"""
for r in roster:
    found = [x for x in gql(LOOKUP, {"e": r["email"]})["data"]["allAccount"]["edges"] if x["node"]["email"].lower() == r["email"].lower()]
    if found:
        r["account_id"] = found[0]["node"]["id"].split(":")[1]
        r["existing_account"] = True
        print(f"exists   {r['email']} -> {r['account_id']}")
    elif dry:
        print(f"WOULD CREATE {r['email']}")
        continue
    else:
        res = gql(CREATE, {"i": {"email": r["email"], "firstName": r["first"], "lastName": r["last"],
                                 "isActive": True, "profile": "2", "password": secrets.token_urlsafe(48)}})
        out = (res.get("data") or {}).get("CreateUpdateAccount") or {}
        if res.get("errors") or out.get("errors") or not out.get("account"):
            print(f"ERROR    {r['email']}: {res.get('errors') or out.get('errors')}")
            continue
        r["account_id"] = out["account"]["id"].split(":")[1]
        print(f"created  {r['email']} -> {r['account_id']}")
    if not dry:
        res = gql(LINK, {"i": {"id": r["researcher"], "account": r["account_id"]}})
        out = (res.get("data") or {}).get("CreateUpdateResearcher") or {}
        print(f"  link researcher: {res.get('errors') or out.get('errors') or 'ok'}")
roster_path.write_text(json.dumps(roster, indent=1, ensure_ascii=False))
