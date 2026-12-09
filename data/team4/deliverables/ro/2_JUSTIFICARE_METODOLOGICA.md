# Justificarea metodologică · IncNav Data Dissemination · Statonauts (Team 4)

**De ce se potrivesc acești indicatori dimensiunii.** Propunem 3 indicatori, fiecare legat de un text al organizatorilor:
- **I1 Disponibilitate și găsire** (componentele D1, D7): primul indicator ilustrativ din IncNav Background paper, statistici oficiale disponibile public, și întrebarea din Task Outline „pot utilizatorii găsi statisticile”.
- **I2 Format deschis și documentat** (D2, D5, D6): al doilea indicator ilustrativ, formate accesibile, citibile de mașină, cu metadate, și întrebarea din Task Outline „într-un format deschis”.
- **I3 Actualitate și detaliu** (D3, D4): întrebările din Task Outline „cât de des sunt actualizate” și „cât de mult pot fi dezagregate”.

Componentele din I1 și I2 trec de minimul cerut, pentru că pilotul României a arătat că minimul nu ajunge. Un fișier poate fi deschis, lunar și listat pe portalul național și totuși să inducă în eroare. Fișierul de azil al IGI acoperă, fără să o spună, doar cetățenii ucraineni (20 din 22 de luni; McNemar p_Holm = 0,0003). De aceea I2 verifică și dacă populația, conceptul și metoda sunt declarate (D5) și dacă cifra poate fi reconciliată cu o referință folosind doar informații publicate (D6). I1 verifică și dacă producătorul trimite la datele lui și dacă rutele sunt stabile (D7).

**Metodologia v2 (auditul final, 30 nov. 2026) și v2.2 (1 dec. 2026).** Un defect se notează într-o singură componentă. Licența trece din D5 în D2, completitudinea iese din D2, iar conflictele de concept ies din D6, pentru că D5 le notează deja. D3 și D4 se măsoară pe fiecare statistică. D7 renunță la „publică institutul de statistică”. În v2.2, fiecare publicare primește credit pentru partea din populație pe care o acoperă, iar pragurile de întârziere depind de periodicitate. v1 (49,8) rămâne baseline. Detalii: `2b_…EXTENDED.md`, `METHODOLOGY_AUDIT_V2.md`.

**Cum se sprijină pe cadrele și standardele existente.**
- **ODIN:** elementele de deschidere (citibil de mașină, licență), scala 0–100 și regula că o statistică nepublicată ia 0 pe fiecare element.
- **SPI, pilonul 2 (Banca Mondială), și GSBPM, faza 7:** practicile de publicare și rezultatele diseminării. **PARIS21** (Statistical Capacity Monitor) privește finanțarea (ODD 17.18.3), deci îl folosim la bonus, nu în D1–D7.
- **EGRISS IRRS/IROSS:** grupurile de populație și defalcările din spatele lui D4. Cetățenia nu e tratată niciodată ca statut.
- **Ce adăugăm:** acoperirea pe grupurile EGRISS, un test că definiția se potrivește cu cifra și un semnal de protecție pentru celulele mici.

**Granițele cu celelalte dimensiuni.** *Data Production* întreabă dacă oamenii sunt identificați în surse; noi întrebăm dacă ce se produce e publicat, lizibil și accesibil. *Governance* acoperă mandatele, *Data Use* începe după ce utilizatorul are cifra, iar *Meaningful Participation* e separată: o atingem doar prin diagnosticul de limbă (C5) și prin restituirea rezultatelor în ucraineană.

**Alternative analizate și respinse.**
1. **Numărul de seturi de pe portal:** volumul nu e acoperire (424 de seturi românești pe data.europa.eu, 12% cu metadate „bune”).
2. **Estimarea populației** (captură–recaptură, arii mici): cere microdate, deci ține de Data Production.
3. **Cetățenia ucraineană ca aproximare a statutului:** contrazice EGRISS; fișierul IGI arată prejudiciul.
4. **Evaluarea portalurilor de către experți:** înlocuită de o codare pe reguli, cu dovadă pentru fiecare cod.
5. **Metricile de căutare (MRR, Recall@k) în scor:** dependente de portal și de judecata relevanței; le-am măsurat cu un protocol reproductibil, dar le păstrăm ca diagnostic.

**Alegerile de scorare.** Scorul e media celor 3 indicatori (I1 77,5, I2 39,6, I3 24,4), deci ponderile nu depind de câte componente are un indicator. Numitorul rămâne 6, nu „statisticile publicate”: varianta aceea lasă o publicare nouă, minimală, să *scadă* scorul (testat pe date reale: Bulgaria 58,2 → 57,8).
- **Categorii:** praguri fixe (25/50/75), testate cu ponderi Dirichlet, praguri ±5 și coduri parțiale 0,25–0,75 (20.000 de extrageri).
- **Rezultat:** România 47,2, „scăzut” (interval 90%: 31,3–67,6 cu orice ponderi, 40,6–54,7 cu întrebările ponderate aproximativ egal; metodologia v2.2, v1 49,8 păstrat); necunoscutele = 0,5, limite 42,1–55,4. D6 folosește 6 locuri fixe, cu același concept; auditul cu 13 verificări rămâne diagnostic.

**Transferabilitate.** Aceleași reguli dau Bulgaria 55,0 și Polonia 74,1 (asistat de AI, verificat orb de doi oameni și adjudecat): un test al metodei, nu un clasament.

**Ce nu afirmăm.**
- Nu e o evaluare IncNav oficială a României.
- Nu spunem că seria protecției temporare e greșită, doar că cele două definiții oficiale ale ei se contrazic.
- Validitatea convergentă nu e demonstrată: nu există o măsură externă a diseminării pentru aceste populații. Verificarea cu SPI e neconcludentă (ρ = −0,07, n = 30, interval restrâns).
