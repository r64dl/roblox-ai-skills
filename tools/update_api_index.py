"""Generate the lookup files for the roblox-engine-api and roblox-open-cloud-api skills.
Usage: update_api_index.py <checkout of github.com/Roblox/creator-docs> skills
Needs PyYAML.
Only names, signatures and tags are taken; prose descriptions are not copied."""
import sys, json, re, shutil
from pathlib import Path
import yaml
docs = Path(sys.argv[1]) / "content/en-us/reference"
out = Path(sys.argv[2])
E = docs / "engine"
ref = out / "roblox-engine-api/references"
shutil.rmtree(ref, ignore_errors=True); ref.mkdir(parents=True)
version = (E / "STUDIO_VERSION").read_text().split()[0]
load = lambda p: yaml.load(p.read_text(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
def files(kind): return [load(p) for p in sorted((E / kind).glob("*.yaml"), key=lambda p: p.stem.lower())]
one = lambda s: re.sub(r"\s+", " ", str(s)).strip()
def short(name): return re.split(r"[.:]", name, maxsplit=1)[-1]
def params(m):
    r = []
    for p in m.get("parameters") or []:
        s = one(p["name"])
        if p.get("type") not in (None, ""): s += ": " + one(p["type"])
        if p.get("default") not in (None, ""): s += " = " + one(p["default"]).replace("False", "false").replace("True", "true")
        r.append(s)
    return "(" + ", ".join(r) + ")"
def rets(m):
    r = [one(x["type"]) for x in m.get("returns") or [] if x.get("type")]
    if not r: return ""
    return " -> " + (r[0] if len(r) == 1 else "(" + ", ".join(r) + ")")
SHOW = {"Deprecated": "deprecated", "Yields": "yields", "CanYield": "can yield", "ReadOnly": "read-only",
        "NotReplicated": "not replicated", "NotScriptable": "not scriptable", "Hidden": "hidden"}
def flags(m):
    f = [SHOW[t] for t in m.get("tags") or [] if t in SHOW]
    s = m.get("security")
    n = lambda x: str(x).replace("Security", "")
    if isinstance(s, dict):
        r, w = s.get("read"), s.get("write")
        if r not in (None, "None"): f.append(f"{n(r)} only")
        elif w not in (None, "None"): f.append(f"write: {n(w)} only")
    elif s not in (None, "None"): f.append(f"{n(s)} only")
    return f"  [{', '.join(f)}]" if f else ""
def head(y, folder):
    t = [SHOW.get(x, x) for x in y.get("tags") or [] if x in ("Deprecated", "Service", "NotCreatable")]
    t = ["not creatable" if x == "NotCreatable" else x.lower() for x in t]
    l = f"## {y['name']}\n"
    inh = y.get("inherits") or []
    bits = []
    if inh: bits.append("Inherits " + ", ".join(inh))
    if t: bits.append(", ".join(t))
    bits.append(f"https://create.roblox.com/docs/reference/engine/{folder}/{y['name'].replace(' globals', 'Globals')}")
    return l + ". ".join(bits) + "\n"
def section(title, rows): return f"\n{title}:\n" + "\n".join("- " + r for r in rows) + "\n" if rows else ""
def body(y, sep=":"):
    s = ""
    s += section("Constructors", [f"{y['name']}.{short(m['name'])}{params(m)}{flags(m)}" for m in y.get("constructors") or []])
    s += section("Constants", [f"{short(m['name'])}: {one(m.get('type',''))}{flags(m)}" for m in y.get("constants") or []])
    s += section("Properties", [f"{short(m['name'])}: {one(m.get('type',''))}{flags(m)}" for m in y.get("properties") or []])
    s += section("Methods", [f":{short(m['name'])}{params(m)}{rets(m)}{flags(m)}" for m in y.get("methods") or []])
    s += section("Functions", [f"{m['name'] if '.' in m['name'] else (m['name'])}{params(m)}{rets(m)}{flags(m)}" for m in y.get("functions") or []])
    s += section("Events", [f"{short(m['name'])}{params(m)}{flags(m)}" for m in y.get("events") or []])
    s += section("Callbacks", [f"{short(m['name'])}{params(m)}{rets(m)}{flags(m)}" for m in y.get("callbacks") or []])
    ops = []
    for m in y.get("math_operations") or []:
        ops.append(f"{one(m.get('type_a'))} {m.get('operation')} {one(m.get('type_b'))} -> {one(m.get('return_type'))}")
    return s + section("Operators", ops)
note = f"Generated from Roblox creator-docs (CC BY 4.0), Studio {version}. Names, signatures and tags only.\n"
index = []
def split(kind, items, render, limit=60000):
    """Pack rendered entries into alphabetical files, starting a new one past the limit."""
    groups, cur, size = [], [], 0
    for y in items:
        t = render(y)
        if cur and size + len(t) > limit: groups.append(cur); cur, size = [], 0
        cur.append((y["name"], t)); size += len(t)
    groups.append(cur)
    for i, g in enumerate(groups, 1):
        fn = f"{kind}-{i:02d}.md" if len(groups) > 1 else f"{kind}.md"
        (ref / fn).write_text(f"# {kind.title()}: {g[0][0]} to {g[-1][0]}\n\n{note}\n" + "\n".join(t for _, t in g))
        index.append((fn, kind, g[0][0], g[-1][0], [n for n, _ in g]))
classes = files("classes")
split("classes", classes, lambda y: head(y, "classes") + body(y))
split("datatypes", files("datatypes"), lambda y: head(y, "datatypes") + body(y))
split("libraries", files("libraries"), lambda y: head(y, "libraries") + body(y))
split("globals", files("globals"), lambda y: head(y, "globals") + body(y))
split("enums", files("enums"), lambda y: f"## {y['name']}{flags(y)}\n" + ", ".join(f"{i['name']}={i['value']}" + ("(deprecated)" if "Deprecated" in (i.get("tags") or []) else "") for i in y.get("items") or []) + "\n")
s = f"# Index\n\n{note}\nFind the name, then open the file it is listed under.\n"
for fn, kind, a, b, names in index: s += f"\n## {fn}\n{', '.join(names)}\n"
(ref / "index.md").write_text(s)
dep = []
for y in classes:
    if "Deprecated" in (y.get("tags") or []): dep.append(f"- {y['name']} (whole class)"); continue
    n = [short(m["name"]) for k in ("properties", "methods", "events", "callbacks") for m in y.get(k) or [] if "Deprecated" in (m.get("tags") or [])]
    if n: dep.append(f"- {y['name']}: {', '.join(n)}")
(ref / "deprecated.md").write_text(f"# Deprecated classes and members\n\n{note}\nDo not use these in new code.\n\n" + "\n".join(dep) + "\n")
svc = [y["name"] for y in classes if "Service" in (y.get("tags") or [])]
(ref / "services.md").write_text(f"# Services\n\n{note}\nGet each one with `game:GetService(\"Name\")`. Some are for Roblox or plugins only: check the class entry.\n\n" + "\n".join("- " + n for n in svc) + "\n")
print("engine", version, len(classes), "classes", sum(len(y.get(k) or []) for y in classes for k in ("properties","methods","events","callbacks")), "members", len(index), "files")
# Open Cloud
o = json.load(open(docs / "cloud/openapi.json"))
cr = out / "roblox-open-cloud-api/references"
shutil.rmtree(cr, ignore_errors=True); cr.mkdir(parents=True)
groups = {}; n = skipped = 0
def res(p):
    if "$ref" in p:
        x = o
        for k in p["$ref"].lstrip("#/").split("/"): x = x[k]
        return x
    return p
def sch(s):
    if not s: return "?"
    if "$ref" in s: return s["$ref"].split("/")[-1]
    if s.get("type") == "array": return sch(s.get("items")) + "[]"
    if s.get("properties"):
        req = s.get("required") or []
        return "{ " + ", ".join(k + ("" if k in req else "?") + ": " + sch(v) for k, v in s["properties"].items()) + " }"
    return s.get("type", "object")
def body_of(content):
    ct = "application/json" if "application/json" in content else next(iter(content), "?")
    return f"{ct} {sch((content.get(ct) or {}).get('schema'))}"
for path, ops in o["paths"].items():
    for verb, op in ops.items():
        if verb not in ("get","post","put","patch","delete"): continue
        auth = {k for x in op.get("security") or [] for k in x}
        host = ((op.get("servers") or ops.get("servers") or [{}])[0]).get("url", "https://apis.roblox.com")
        official = auth & {"roblox-api-key", "roblox-oauth2"}
        # Browser-cookie endpoints are left out: Roblox advises against using them, and cookies are account credentials.
        if (auth and not official) or host == "https://auth.roblox.com": skipped += 1; continue
        n += 1
        t = f"### {verb.upper()} {path if host == 'https://apis.roblox.com' else host + path}\n"
        if op.get("summary"): t += one(op["summary"]) + "\n"
        if op.get("deprecated"): t += "- **Deprecated**\n"
        ps = [res(p) for p in op.get("parameters") or []]
        for loc in ("path", "query", "header"):
            r = [p["name"] + ("" if p.get("required") else "?") + ": " + sch(p.get("schema")) for p in ps if p.get("in") == loc]
            if r: t += f"- {loc}: {', '.join(r)}\n"
        rb = op.get("requestBody")
        if rb:
            rb = res(rb)
            t += "- body: " + body_of(rb.get("content") or {}) + "\n"
        ok = next((res(v) for k, v in (op.get("responses") or {}).items() if k.startswith("2")), {})
        rs = sorted({sch(c.get("schema")) for c in (ok.get("content") or {}).values()} - {"?"})
        if rs: t += "- returns: " + ", ".join(rs) + "\n"
        t += "- auth: " + (", ".join({"roblox-api-key": "API key", "roblox-oauth2": "OAuth 2.0"}[a] for a in sorted(official)) or "none listed") + "\n"
        if (op.get("x-roblox-engine-usability") or {}).get("apiKeyWithHttpService"): t += "- callable from HttpService in a game with an API key secret\n"
        if op.get("x-roblox-stability"): t += f"- stability: {one(op['x-roblox-stability']).lower()}\n"
        sc = [x["name"] for x in op.get("x-roblox-scopes") or []]
        if sc: t += "- scopes: " + ", ".join(sc) + "\n"
        groups.setdefault((op.get("tags") or ["Other"])[0], []).append(t)
cn = f"Generated from the Roblox Open Cloud OpenAPI file in creator-docs (CC BY 4.0). Base URL https://apis.roblox.com. `?` marks an optional parameter.\n"
idx = "# Index\n\n" + cn + "\n"
names = {}
def used(text): return {w for w in re.findall(r"[A-Za-z_][\w.]*", text) if w in o["components"]["schemas"]}
todo = set()
for g in groups.values():
    for t in g:
        for line in t.splitlines():
            if line.startswith(("- body:", "- returns:", "- query:")): todo |= used(line)
while todo:
    k = todo.pop()
    if k in names: continue
    sc = o["components"]["schemas"][k]
    req = set(sc.get("required") or [])
    if sc.get("enum"): names[k] = "enum " + " | ".join(map(str, sc["enum"]))
    else:
        names[k] = "{ " + ", ".join(f + ("" if f in req else "?") + ": " + sch(v) for f, v in (sc.get("properties") or {}).items()) + " }" if sc.get("properties") else sch({k2: v for k2, v in sc.items() if k2 != "$ref"})
    todo |= used(names[k]) - set(names)
rows = [f"- **{k}**: {v}\n" for k, v in sorted(names.items(), key=lambda x: x[0].lower())]
parts, size = [[]], 0
for row in rows:
    if size + len(row) > 60000: parts.append([]); size = 0
    parts[-1].append(row); size += len(row)
idx += "Request and response shapes are in: " + ", ".join(f"[schemas-{i}.md](schemas-{i}.md)" for i in range(1, len(parts) + 1)) + " (alphabetical).\n\n"
for i, p in enumerate(parts, 1): (cr / f"schemas-{i}.md").write_text(f"# Schemas {i}\n\n{cn}\n" + "".join(p))
for g in sorted(groups):
    fn = re.sub(r"[^a-z0-9]+", "-", g.lower()).strip("-") + ".md"
    (cr / fn).write_text(f"# {g}\n\n{cn}\n" + "\n".join(groups[g]))
    idx += f"- [{g}]({fn}): {len(groups[g])} endpoints\n"
(cr / "index.md").write_text(idx)
print("cloud", n, "endpoints", len(groups), "groups", skipped, "skipped")
