"""Recalculează amprentele din data/provenance.json pentru fișierele regenerate la auditul din 28.11.2026.
Păstrează amprenta anterioară în câmpul sha256_inainte_de_audit și adaugă o notă. Rulare din rădăcina site-ului."""
import hashlib
import json

TEXT = {'.csv', '.md', '.json', '.py', '.txt', '.html', '.htm', '.ipynb', '.sh', '.js', '.css', '.xml', '.svg'}
P = json.load(open('data/provenance.json', encoding='utf-8'))
changed = []
for e in P['files']:
    b = open(e['site_path'], 'rb').read()
    ext = e['site_path'][e['site_path'].rfind('.'):].lower()
    if ext in TEXT:
        b = b.replace(b'\r\n', b'\n')
    h = hashlib.sha256(b).hexdigest()
    if h != e['sha256']:
        e.setdefault('sha256_inainte_de_audit', e['sha256'])
        e['sha256'] = h
        e['archive_match'] = False
        note = 'regenerat la auditul din 28.11.2026 (run_all.sh, Python 3.12, același instantaneu din 24.11.2026); versiunea anterioară în data/team4/_legacy/2026-11-27_inainte_de_audit/'
        e['redaction'] = (e.get('redaction', '') + ' · ' + note).strip(' ·')
        changed.append(e['site_path'])
P['audit_2026_11_28'] = {'fisiere_reamprentate': len(changed), 'nota': 'Fișierele regenerate din scripturi au amprente noi; diferențele de valori sunt listate în data/team4/analysis/audit/reproducere_comparatie.json.'}
json.dump(P, open('data/provenance.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(changed), 'fișiere reamprentate')
for c in changed:
    print(' ', c)
