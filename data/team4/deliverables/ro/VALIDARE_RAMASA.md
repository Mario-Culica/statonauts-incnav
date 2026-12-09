# Validarea rămasă și munca umană care mai trebuie făcută

Aceste sarcini nu pot fi făcute de software. Niciuna nu a fost simulată sau completată cu rezultate AI prezentate drept muncă umană.

## 1. Adnotarea umană independentă

| Sarcina | Ce există | Ce lipsește | Unde |
|---|---|---|---|
| Recodarea codurilor D1–D7 pentru România (sarcina E, 42 de itemi) | **făcută pe 6 dec. 2026 de un membru al echipei, orb**: acord 71% cu codurile asistate de AI, κ 0,63; 12 diferențe adjudecate la sursă; o eroare corectată (legătura IGI, 42,5 → 45,8); codurile asistate de AI corecte la 39 din 42 după adjudecare | un al doilea membru al echipei a codat orb aceiași 42 de itemi pe 8 dec. 2026: acord 71,4% între cei doi oameni, κ 0,65; cele 12 dezacorduri om–om au fost adjudecate la sursă pe 8 dec. 2026 | `validare/adnotari/A.json`, `validare/adnotari/adjudecare_E.json`, `validare/rezultate/E_A_vs_model.json` |
| Verificările pe statistică (sarcina V, 108 itemi) și codurile pilot pentru Bulgaria și Polonia (sarcina P, 50 de itemi) | **codate orb de doi membri ai echipei**: V 55,6%, κ 0,50; P 56,0%, κ 0,49 | adjudecarea celor 48 (V) și 22 (P) dezacorduri, apoi recalcularea din codurile adjudecate | `validare/adnotari/A.json`, `validare/adnotari/B.json`, `validare/rezultate/RAPORT_VALIDARE.md` |
| Codul D7 „link” pentru Polonia | verificarea automată (6 dec. 2026) nu găsește un link direct de pe pagina UdSC „Statystyki migracyjne” la fișiere sau la dane.gov.pl, doar submeniuri (Raporty okresowe → Raporty miesięczne → an); fișa spune da | un om decide dacă un link la trei clicuri contează | `validare/rezultate/D7_link_autocheck.json` |
| Recodarea canalului național (24 de celule: 6 statistici de bază × 4 canale) | fișa goală, instrucțiunile, scriptul kappa, formularul în browser; un audit al surselor asistat de AI (nu e orb, 3 dec. 2026) | un al doilea codor uman, orb față de codarea echipei (planificat) | `recodare/`, `pages/recodare.html` |
| Extragerea afirmațiilor NLP și decizia de audit (regulile actuale) | un eșantion de 40 de cazuri codat pe o versiune mai veche a regulilor de un analist și o a doua trecere asistată de AI | un eșantion stratificat nou, pe regulile **actuale**, codat de doi oameni | protocolul de mai jos |
| Regula Data Use v2 (afirmații statistice, atribuirea sursei) | regula v2 ajustată pe aceleași 24 de afirmații pe care e evaluată | un eșantion nou de afirmații din documente nefolosite la ajustare | protocolul de mai jos |
| Codarea metodologiei v2.2 și IncNav-X | sarcinile V (108 itemi) și K, I, O, Q, X, Z, M din laborator | codori umani | `validare/utilizatori.html`, `docs/echipa/START_HERE_HUMAN_VALIDATION.md` |

**Recall (adăugat pe 29.11.2026):** eșantionul NLP nou (sarcina A) pornește de la propozițiile extrase, deci măsoară în principal precizia. Sarcina R eșantionează 30 de pagini întregi, independent de extractor (trei straturi de vocabular, probabilitățile de includere păstrate pe pagină). Codorii listează fiecare afirmație statistică de pe pagină. `calculeaza_validare.py` raportează apoi recall-ul pe cele două cantități țintă ale extractorului (cereri de azil, beneficiari de protecție temporară), ponderat și neponderat, plus acordul codorilor asupra numărului de afirmații pe pagină. Nerulat încă.

### Protocolul pentru o adnotare NLP nouă (pregătit, nerulat)

1. **Eșantionul.** Se rulează din nou `analysis/nlp.py`; se extrag 60 de afirmații din `nlp/N2_N3_afirmatii_extrase_si_verificate.csv`, stratificat după verdict (toate cele 10 afirmații comparabile, 25 „necomparabile”, 25 la întâmplare), seed 20261128.
2. **Unitatea și criteriile** (fiecare 0/1, plus o notă):
   - *metrica corectă*: propoziția raportează cereri de azil sau beneficiari de protecție temporară, cum a fost codat;
   - *valoarea corectă*: numărul extras e exact numărul din propoziție (separatorii de mii rezolvați), indiferent dacă e statistica potrivită;
   - *anul corect*: anul de referință al numărului, nu anul documentului;
   - *domeniul*: total național / subpopulație (cetățenie, procedură, centru) / altă țară / neclar, decis doar din text, niciodată din mărimea numărului;
   - *decizia de audit corectă*: dat fiind domeniul, verdictul (comparabil / necomparabil; sub 2%, 2–5%, peste 5%) e cel pe care l-ar da un analist atent.
3. **Codorii.** Două persoane care nu au scris regulile, lucrând independent, cu pagina PDF sursă deschisă.
4. **Raportul.** Acordul pe criteriu, κ Cohen cu interval bootstrap, PABAK, indicele de prevalență; precizia, recall-ul și F1 pe clasă pentru verdict; matricea de confuzie; taxonomia erorilor (OCR/format numeric, an greșit, domeniu greșit, tabel vs text).
5. Etichetele asistate de AI **nu** se folosesc în locul niciunui codor.

## 2. Clarificările instituționale

- **IGI:** de ce foaia de azil din datele deschise acoperă doar cetățenii ucraineni și de ce iulie–august 2026 urmează totalul; dacă „cumulat” (201.890) e gândit ca stoc; diferența din 2024 față de Eurostat (162.147 vs 179.735).
- **INS:** data de publicare și licența de reutilizare pentru matricea TEMPO POP105B (apatrizi, 293 la 1.1.2025, aceeași serie trimisă la Eurostat) și cum se leagă de recensământ (61).
- **IGI / data.gov.ro:** datele originale de publicare ale fișierelor lunare (`metadata_created` din CKAN e folosit ca aproximare a publicării).
- **Guvernul:** dacă raportul lunar de integrare (oprit după aprilie 2025) va fi reluat; de ce textul și tabelul 2 diferă (6.104 vs 6.112 contracte).

## 3. Documente sau date indisponibile offline

- Seria mondială SPI a Băncii Mondiale, pentru a compara variabilitatea aceleiași variabile SPI în Europa și în afara ei (validitate, AUD-30).
- Task Outline-ul și Background paper-ul IncNav originale sunt materiale ale organizatorilor și nu sunt redistribuite; corespondența din `RAPORT_AUDIT_INTERN.md` §5 le citează.

## 4. Evaluări suplimentare de țară

Analiza pe 31 de țări e o **triere automată pe portal**, nu o evaluare națională completă. E nevoie de o evaluare manuală completă, cu aceeași fișă de codare, pentru cel puțin două țări cu acoperire contrastantă pe portal (de exemplu una fără seturi colectate, ca Finlanda, și una cu multe, ca Grecia). Nefăcută; nu pretindem nicio replicare de către evaluatori independenți. Bulgaria și Polonia sunt piloți, codați cu asistență AI, verificați orb de doi oameni și adjudecați.

## 5. Validarea de către experți externi

- Revizuirea selecției celor 6 statistici și a deciziilor de aplicabilitate de către un statistician EGRISS sau UNHCR.
- Revizuirea pragului pentru celulele mici (5) și a recomandărilor de protecție de către un specialist în controlul dezvăluirii.
- Revizuirea grupării în 3 indicatori (I1–I3) față de cadrul IncNav, de către organizatori.

## 6. Netestat

- Rularea completă a `run_all.sh` pe macOS (rulat local pe Windows; pe Linux, fiecare push pe GitHub rulează verificările cu Python 3.9 și 3.12).
