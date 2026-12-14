import json, sys, pathlib, requests
BASE = "https://backend.basedosdados.org/graphql"
creds = json.loads((pathlib.Path.home() / ".basedosdados/credentials.json").read_text())["prod"]
r = requests.post(BASE, json={"query": "mutation($e:String!,$p:String!){ tokenAuth(email:$e,password:$p){ token } }",
                              "variables": {"e": creds["email"], "p": creds["password"]}}, timeout=30)
tok = r.json()["data"]["tokenAuth"]["token"]
query = pathlib.Path(sys.argv[1]).read_text()
variables = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
r = requests.post(BASE, json={"query": query, "variables": variables}, headers={"Authorization": f"Bearer {tok}"}, timeout=60)
print(json.dumps(r.json(), indent=1, ensure_ascii=False))
