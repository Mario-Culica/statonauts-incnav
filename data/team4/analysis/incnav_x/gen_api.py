import ast, os, sys
sys.stdout.reconfigure(encoding="utf-8")
D = chr(92) * 2 + "?" + chr(92) + os.path.abspath(sys.argv[1]); out = ["# IncNav-X · documentația API (generată automat din docstring-uri)", "", "Generată de `incnav_x/gen_api.py`. Fiecare modul, cu funcțiile publice și descrierea lor.", ""]
for f in sorted(os.listdir(D)):
    if not f.endswith(".py") or f.startswith("gen_"):
        continue
    t = ast.parse(open(os.path.join(D, f), encoding="utf-8").read())
    out.append(f"## `{f}`"); doc = ast.get_docstring(t)
    if doc:
        out.append(doc.strip().split("\n\n")[0]); out.append("")
    for n in t.body:
        if isinstance(n, ast.FunctionDef) and not n.name.startswith("_"):
            args = ", ".join(a.arg for a in n.args.args)
            d = (ast.get_docstring(n) or "").strip().split("\n")[0]
            out.append(f"- `{n.name}({args})`" + (f": {d}" if d else ""))
    out.append("")
open(os.path.join(D, "API.md"), "w", encoding="utf-8", newline="\n").write("\n".join(out)); print(len(out), "linii")
