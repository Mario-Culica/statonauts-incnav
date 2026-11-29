"""Descarcă de pe data.unhcr.org cele 3 documente UNHCR din corpusul NLP și verifică amprenta SHA-256.
Sunt publice (verificat 29.11.2026); copiile primite de la echipă sunt identice bit cu bit.
Rulare din data/team4/: python analysis/input/descarca_documente_unhcr.py"""
import csv, hashlib, os, sys, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
TEAM4 = os.path.abspath(os.path.join(HERE, "..", ".."))
for r in csv.DictReader(open(os.path.join(HERE, "documente_unhcr_publice.csv"), encoding="utf-8")):
    dest = os.path.join(TEAM4, *r["fisier_local"].split("/"))
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    url = r["url_public"].replace("/documents/details/", "/documents/download/")
    b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read()
    ok = hashlib.sha256(b).hexdigest() == r["sha256"]
    if ok:
        open(dest, "wb").write(b)
    print(("OK  " if ok else "DIFERIT, nesalvat  ") + r["titlu"])
