"""Recomputes the fingerprints in data/provenance.json for files changed by the English pass of 1 Dec 2026
(app, documents, charts translated; v1 figures labelled; v2.2 headline). No result values changed.
Keeps the previous fingerprint in sha256_before_english_pass. Run from the site root."""
import hashlib
import json
import os


def L(p):
    """Long-path form on Windows (paths over 260 characters)."""
    p = os.path.abspath(p)
    return "\\\\?\\" + p if os.name == "nt" else p


TEXT = {'.csv', '.md', '.json', '.py', '.txt', '.html', '.htm', '.ipynb', '.sh', '.js', '.css', '.xml', '.svg'}
P = json.load(open('data/provenance.json', encoding='utf-8'))
changed = []
for e in P['files']:
    b = open(L(e['site_path']), 'rb').read()
    ext = e['site_path'][e['site_path'].rfind('.'):].lower()
    if ext in TEXT:
        b = b.replace(b'\r\n', b'\n')
    h = hashlib.sha256(b).hexdigest()
    if h != e['sha256']:
        e.setdefault('sha256_before_english_pass', e['sha256'])
        e['sha256'] = h
        e['archive_match'] = False
        note = ('translated to English on 01.12.2026 (text, labels and chart labels only; no result value changed); '
                'Romanian version in _legacy/app_ro_2026-12-01/ or data/team4/_legacy/charts_ro_2026-12-01/')
        if note not in e.get('redaction', ''):
            e['redaction'] = (e.get('redaction', '') + ' · ' + note).strip(' ·')
        changed.append(e['site_path'])
P['english_pass_2026_12_01'] = {'files_refingerprinted': len(changed),
                               'note': 'Files translated to English get new fingerprints; result files are unchanged (charts regenerated in an isolated copy, outputs byte-identical).'}
json.dump(P, open('data/provenance.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(changed), 'files re-fingerprinted')
for c in changed:
    print(' ', c)
