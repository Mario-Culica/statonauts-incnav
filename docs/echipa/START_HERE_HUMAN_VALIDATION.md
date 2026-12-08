# Validarea umană: începe de aici

Acest fișier e pentru tine și pentru colegul care va adnota. Ghidul detaliat al sarcinilor E, V, P, A, R, B, C, D, G și F rămâne `docs/echipa/HUMAN_TASKS_START_HERE.md`. Aici sunt pașii exacți, inclusiv sarcinile noi IncNav-X (K, I, O, Q) și testul cu utilizatori.

## 1. Pornești aplicația

Rulează, din dosarul repository-ului:

```bash
bash run_annotation.sh
```

Fără bash, rulează `python validare/server.py`.

Apoi deschizi:
- laboratorul de adnotare: http://localhost:8770/validare/
- testul cu utilizatori: http://localhost:8770/validare/utilizatori.html
- sarcina U (Data Use pe documente noi, 84 de fraze, ≈ 42 min de codor) este în laborator, în pachetele „recomandat” și „extins”
- chestionarul de ponderi (5–10 minute, 5–10 persoane din afara echipei): http://localhost:8770/validare/ponderi.html; apoi `python data/team4/analysis/v2/ponderi_elicitate.py`
- aplicația IncNav-X, ca să vezi contextul: http://localhost:8770/pages/incnavx.html

## 2. Ordinea sarcinilor (după impactul asupra validității)

| # | Sarcina | Itemi | Timp pe persoană | Cine |
|---|---|---|---|---|
| 1 | **V** · codurile v2.2 ale României | 36 | ≈ 35 min | tu (A) și colegul (B), separat |
| 2 | **E** · codarea D1–D7 | 42 | ≈ 55 min | A și B |
| 3 | **Q** · cheia testului cu utilizatori (înainte de primul participant!) | 14 | ≈ 10 min | A și B |
| 4 | **K** · relația dintre două cifre (Knowledge Graph) | 35 + 3 exerciții | ≈ 25 min | A și B |
| 5 | **P** · pilotul Bulgaria și Polonia | 50 | ≈ 65 min | A și B |
| 6 | **A** și **R** · NLP: precizie și recall | 60 + 30 de pagini | ≈ 85 min | A și B |
| 7 | **I** · invizibilitatea (statistică × motiv) | 30 + 2 exerciții | ≈ 20 min | A și B |
| 8 | **O** · alertele observatorului | 3 + 1 exercițiu | ≈ 5 min | A și B |
| 8b | **X** · verdictele auditului adversarial | 20 + 1 exercițiu | ≈ 15 min | A și B |
| 8c | **Z** · Data Production (e statistica produsă?) | 18 | ≈ 15 min | A și B |
| 8d | **M** · Meaningful Participation (documente) | 6 | ≈ 15 min | A și B (fără cod automat) |
| 9 | B, C, D, G, F · volumul „recomandat” | — | ≈ 65 min | A și B |
| 10 | **testul cu utilizatori** | 14 sarcini pe participant | ≈ 30–60 min pe participant | 5–10 participanți reali, nu membri ai echipei |

**Total pentru sarcinile 1–8d:** circa 5 ore și 45 de minute pe persoană, în mai multe sesiuni. Aplicația reia de unde ai rămas.

## 3. Cum lucrezi un item

1. Alegi **Adnotatorul A** sau **B** și volumul „recomandat” (conține K, I, O, Q, X, Z, M).
2. Citești întrebarea, criteriul și contextul, apoi deschizi sursa dacă e nevoie.
3. Alegi varianta cu tastele 1–9 și scrii **motivul** (obligatoriu la K, I, O, Q, X, Z, M și E).
4. „Dovezi insuficiente” e un răspuns valid. Nu ghici.
5. `Enter` trimite, `N` sare la următorul item necompletat, `S` sare, `U` marchează „nesigur”.
6. Primii itemi marcați „EXERCIȚIU” îți arată răspunsul corect și nu se numără.
7. Codul AI apare **doar după ce blochezi toată sarcina**. Nu te uita la răspunsurile colegului până nu terminați amândoi.

## 4. Ce face colegul, independent

- Primește repository-ul. Pentru sarcinile E și P primește și arhivele de date (vezi `docs/echipa/HUMAN_TASKS_START_HERE.md`).
- Alege **Adnotatorul B** și face aceleași sarcini, pe calculatorul lui.
- Exportă fișierul cu butonul „Exportă adnotările” și îl pune în `validare/adnotari/B.json`.

## 5. Testul cu utilizatori

- **Participanții:** oameni care **nu** au lucrat la proiect (studenți, jurnaliști, ONG-uri, dacă se poate și o persoană strămutată). Le dai linkul `validare/utilizatori.html` pe calculatorul tău sau al lor, cu serverul pornit.
- **Înainte:** verifică cheia (sarcina Q). Dacă o cheie e greșită, spune-mi și o corectez înainte de primul participant.
- **Ce colectăm:** pagina cere consimțământul și nu colectează nume, e-mail sau IP. Răspunsurile se salvează în `validare/adnotari/utilizator_<cod>.json`, fișiere care nu intră în git.
- **Probă:** pentru o rulare de probă, bifează „rulare de probă”. Ea nu intră în rezultate.
- **Ce nu facem:** nu ajuți participantul să găsească răspunsul. Notezi doar dacă a cerut ajutor.

## 6. Adjudecarea

- Deschizi http://localhost:8770/validare/adjudecare.html, după ce ambii ați blocat sarcinile.
- Vedeți doar dezacordurile, alegeți decizia împreună și scrieți motivul.
- Răspunsurile originale A și B rămân neschimbate.

## 7. Rezultatele și regenerarea livrabilelor

```bash
python data/team4/analysis/validare/calculeaza_validare.py A B
python data/team4/analysis/incnav_x/retrieval.py
python data/team4/analysis/incnav_x/integrate.py
python data/team4/analysis/incnav_x/offline_demo.py
python tests/test_incnavx.py
```

**Ce calculează fiecare comandă:**
- **Prima:** acordul brut, κ Cohen (ponderat la codurile ordinale), α Krippendorff, Gwet AC1 și AC2 (pătratic, pentru codurile ordinale), intervale bootstrap pe documente, acordul om–AI pentru K, I, O, Q, X, Z și scorul v2.2 recalculat pe codurile fiecăruia, cu același motor ca scorul publicat.
- **A doua:** metricile testului cu utilizatori (succes, răspuns corect, erori de interpretare, abandon, timpul median Kaplan–Meier).
- **Ultimele două:** refac rezultatele IncNav-X și rulează testele.

**De ce aceste metrici:**
- κ ponderat, pentru că codurile E, P și V sunt ordinale.
- AC1, pentru că mai multe categorii sunt foarte dezechilibrate (kappa scade artificial când o categorie domină).
- α, pentru că tolerează itemii fără ambele coduri.
- La K, I, O și Q raportăm acordul nominal și acordul cu codul automat (precizia sistemului față de om).

Apoi spune-mi că ați terminat. Integrez rezultatele în documente, în fișă și în prezentare. Dacă acordul e mic, nu îl ascundem: analizăm cauza și testăm orice regulă revizuită pe un eșantion nou.

## 8. Ce nu poate face AI-ul în locul vostru

Nicio adnotare nu e completată automat. O codare făcută de AI nu e validare umană și nu o prezentăm niciodată așa.
