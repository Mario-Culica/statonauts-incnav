"""IncNav Human Validation Lab – server local (fără internet, fără servicii plătite).

Servește rădăcina repository-ului (aplicația, laboratorul, PDF-urile din data/team4 dacă instantaneul e dezarhivat)
și salvează adnotările în fișiere locale, ca să nu se piardă dacă se golește browserul:
    POST /api/save   {"adnotator": "A", "date": {...}}  → validare/adnotari/<adnotator>.json  + copie cu marcaj de timp în validare/adnotari/istoric/
    GET  /api/list                                     → lista fișierelor de adnotări
    GET  /api/load?adnotator=A                         → ultima versiune salvată
Pornire:  python validare/server.py   (sau: bash run_annotation.sh)   apoi http://localhost:8770/validare/
Se leagă doar la 127.0.0.1: nu e accesibil din rețea."""
import json
import os
import re
import sys
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SAVE = os.path.join(ROOT, "validare", "adnotari")
os.makedirs(os.path.join(SAVE, "istoric"), exist_ok=True)
RAW = os.environ.get("INCNAV_RAW", os.path.join(os.path.expanduser("~"), "stw"))
SAFE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")


class H(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def translate_path(self, path):
        p = super().translate_path(path)
        # Dovezile arhivate (instantaneul din 24.11.2026) nu sunt în git. Dacă nu sunt dezarhivate în data/team4/,
        # le căutăm în dosarul indicat de INCNAV_RAW (implicit ~/stw, unde le ține echipa). Nimic nu se copiază în proiect.
        rel = urlparse(path).path
        # the existence check also needs the long-path form, or a project file over 260 characters
        # would be taken as missing and replaced by an older archived copy
        exists = os.path.exists("\\\\?\\" + os.path.abspath(p) if os.name == "nt" else p)
        if not exists and rel.startswith("/data/team4/"):
            from urllib.parse import unquote
            alt = os.path.join(RAW, *unquote(rel[len("/data/team4/"):]).split("/"))
            if os.path.exists("\\\\?\\" + os.path.abspath(alt) if os.name == "nt" else alt):
                p = alt
        # Windows: căile peste 260 de caractere cer prefixul \\?\ (altfel fișierul nu se poate deschide)
        if os.name == "nt" and len(p) > 240 and not p.startswith("\\\\?\\"):
            p = "\\\\?\\" + os.path.abspath(p)
        return p

    def _json(self, code, obj):
        b = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(b)))
        self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        u = urlparse(self.path)
        if u.path == "/api/list":
            return self._json(200, sorted(f for f in os.listdir(SAVE) if f.endswith(".json")))
        if u.path == "/api/load":
            who = (parse_qs(u.query).get("adnotator") or [""])[0]
            p = os.path.join(SAVE, who + ".json")
            if not SAFE.match(who) or not os.path.exists(p):
                return self._json(404, {"eroare": "nu există"})
            return self._json(200, json.load(open(p, encoding="utf-8")))
        return super().do_GET()

    def do_POST(self):
        if urlparse(self.path).path != "/api/save":
            return self._json(404, {"eroare": "necunoscut"})
        n = int(self.headers.get("Content-Length", "0"))
        try:
            body = json.loads(self.rfile.read(n).decode("utf-8"))
            who = body["adnotator"]
            assert SAFE.match(who)
        except Exception:
            return self._json(400, {"eroare": "cerere invalidă"})
        data = body.get("date", {})
        p = os.path.join(SAVE, who + ".json")
        tmp = p + ".tmp"
        json.dump(data, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        os.replace(tmp, p)  # scriere atomică: fișierul vechi nu se strică dacă salvarea e întreruptă
        stamp = time.strftime("%Y%m%d-%H%M%S")
        json.dump(data, open(os.path.join(SAVE, "istoric", f"{who}_{stamp}.json"), "w", encoding="utf-8"), ensure_ascii=False)
        return self._json(200, {"salvat": os.path.relpath(p, ROOT), "ora": stamp})

    def log_message(self, fmt, *args):
        if args and "/api/" in str(args[0]):
            sys.stderr.write("[lab] " + (fmt % args) + "\n")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8770"))
    print(f"IncNav Human Validation Lab: http://localhost:{port}/validare/   (Ctrl+C pentru oprire)")
    ThreadingHTTPServer(("127.0.0.1", port), H).serve_forever()
