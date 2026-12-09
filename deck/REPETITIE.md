# Repetiția pitch-ului (15 minute)

Deschide `deck/ro/index.html` și apasă „Note vorbitor”. Cronometrează fiecare repetiție. Ținta e să termini „Închidere” la 15:00, fără să grăbești ultimele trei slide-uri.

| # | Slide | Timp | Fraza-cheie |
|---|---|---|---|
| 1 | Copertă | 0:00–0:45 | Cine suntem și ce dimensiune am ales |
| 2 | Hook | 0:45–2:00 | „47,2 din 100. Sistemul e construit pentru Eurostat.” |
| 3 | Întrebările UNHCR | 2:00–3:00 | Ce cere Task Outline: format deschis, actualitate, dezagregare |
| 4 | Coșul EGRISS | 3:00–4:00 | 6 statistici de bază, plus 13 în coșul de diagnostic |
| 5 | Metoda | 4:00–5:30 | 3 indicatori (I1 = D1, D7; I2 = D2, D5, D6; I3 = D3, D4), fiecare componentă cu numărător și numitor; D3 plafonat la D1 |
| 6 | Rezultatul | 5:30–7:00 | Profilul și decalajul de canal, 49 față de 66 |
| 7 | Dezagregare | 7:00–8:00 | Sex și vârstă da, județe și dizabilitate nu |
| 8 | Harta | 8:00–8:45 | Unde se iau deciziile locale, datele lipsesc |
| 9 | Timpul | 8:45–9:30 | Mai regulat, nu mai rapid |
| 10 | Încrederea | 9:30–9:50 | Fișierul de azil numără doar ucrainenii, fără să spună |
| 11 | Limba | 9:50–10:15 | 0 din 8, și am întors rezultatele în ucraineană |
| 12 | Scalare | 10:15–11:00 | 31 de țări, automat pe canalul internațional |
| 13 | AI | 11:00–11:30 | Demo: „Ce date are Timiș?” |
| 14 | Robustețe | 11:30–12:30 | 31,3–67,6; „scăzut” în 62% din scenarii; spunem deschis |
| 15 | Recomandări | 12:30–13:45 | „O linie în PSNA”, fără date noi |
| 16 | Închidere | 13:45–15:00 | „Datele există. Trebuie doar să ajungă acasă.” |
| 17 | Rezervă demo | — | Doar dacă demo-ul live nu merge |

## Înainte de prezentare

- **Demo:** deschide aplicația local, cu `pages/explorator.html` încărcat. Golește istoricul asistentului (butonul de reîncepere) și testează o dată întrebarea „Ce date are Timiș?”.
- **Rezervă:** dacă nu merge, treci direct la slide-ul 17.
- **Internet:** asistentul nu are nevoie de internet pentru răspunsuri, doar pentru fonturi.

## Întrebări probabile ale juriului

**„De ce 47,2 și nu 43,7?” (v2.2)** Un test adversarial a arătat că o foaie perfectă, dar pentru o mică parte din populație, lua credit ca o publicare completă. Foaia de azil acoperă 38,5% din solicitanți, iar foaia de protecție temporară numără permise, nu stocul. Acum o publicare primește credit doar pentru partea din populație pe care o acoperă. Bulgaria și Polonia nu se schimbă. Toate versiunile rămân arătate.

**„De ce 43,7 și nu 49,8?” (v2/v2.1)** Auditul final a găsit un defect notat de până la trei ori (foaia doar cu ucraineni în D2, D5 și D6), licența pusă la metadate și actualitatea măsurată pe o singură serie. În v2 fiecare defect se notează o dată, iar actualitatea și defalcările se măsoară pe fiecare statistică. Am fixat regulile înainte să ne uităm la rezultate; v1 (49,8) rămâne baseline.

**„De ce 49,8 și nu 54,6?” (v1)**
D3 (actualitatea) e plafonat la D1 (disponibilitatea), ca în ODIN. A publica repede o singură statistică nu înseamnă că sistemul e la zi. Fără plafon ar fi 54,6; spunem asta deschis în fișă.

**„Cine garantează notele codate manual?”**
Fiecare notă are link spre dovadă. Doi membri ai echipei au recodat orb toate codurile: componentele D1–D7 (acord 71%, κ 0,65), codurile pe statistică ale celor trei țări (56%, κ 0,50) și codurile Bulgariei și Poloniei (56%, κ 0,49). Toate dezacordurile au fost adjudecate la sursă pe 8 decembrie 2026, iar regula ferestrei a corectat 3 itemi pe 9 decembrie.

**„Nu e prea complicat? IncNav cere 1–2 indicatori.”**
Un scor pentru IncNav, din 3 indicatori: disponibilitate și găsire, format deschis și documentat, actualitate și detaliu. I1 și I2 sunt cei doi indicatori ilustrativi din Background paper, I3 răspunde la „cât de des” și „cât de detaliat” din Task Outline. Un diagnostic, canal și limbă, care explică de unde vin lacunele. Restul e complementar și nu intră în scor.

**„De ce scorul e media celor 7 componente și nu a celor 3 indicatori?”**
Regula a fost fixată înainte să grupăm componentele, și pe ea e făcută toată analiza de sensibilitate. Media celor 3 indicatori ar fi 50,7, adică „ridicat”. Nu schimbăm regula după ce am văzut rezultatul, ca să nu urcăm nota pe hârtie.

**„De ce limba și canalul nu intră în scor?”**
Decalajul de canal e o diferență între două note calculate din aceleași elemente, deci le-am număra de două ori. Limba relevantă diferă de la o țară la alta (ucraineană aici, arabă sau dari în altă parte), iar scorul trebuie să fie comparabil între țări. Le punem în față ca diagnostic, nu le ascundem.

**„E vina instituțiilor române?”**
Nu. PSNA 2025 spune că lucrarea IGI e făcută ca să transmită datele la Eurostat, iar pentru public prevede doar comunicate. E o alegere de proiectare, iar soluția e ieftină: o linie în fișa PSNA.

**„Se poate aplica în altă țară?”**
Canalul internațional rulează deja automat pentru 31 de țări. Canalul național se codează cu același protocol și aceeași fișă, direct în aplicație (secțiunea „Codează o țară”).

**„Și participarea refugiaților?”**
E o dimensiune separată. Noi am măsurat dacă pot citi datele (0 din 8 în ucraineană) și le-am întors rezultatele. Validarea cu o organizație de refugiați e pasul următor; nu raportăm rezultate pe care nu le avem.

**„Ce faceți cu celulele mici?”**
Semnalul de protecție de la D4: celulele sub 5 persoane trebuie rotunjite sau suprimate înainte de orice dezagregare nouă. Eurostat rotunjește la multiplu de 5, IGI nu.

**„Cum putem verifica noi cifrele?”**
Deschideți `pages/reproducere.html`: pagina refă în browser scorul v2.2 (47,2, plus Bulgaria și Polonia), baseline-ul v1 49,8, simularea Monte Carlo (39,7–58,8), cele 14 intervenții și amprentele celor 93 de fișiere, fără instalare. Toate cele 10 verificări trec. Pentru tot pipeline-ul: `bash data/team4/run_all.sh`.

**„Unde găsim fiecare criteriu din grilă?”**
În `pages/juriu.html`: fiecare întrebare din grila oficială, cu răspunsul și linkul spre dovadă.

**„Ce e IncNav-X?” (anexă, doar dacă se întreabă)** Scorul măsoară dacă cifrele există. IncNav-X măsoară dacă oamenii le pot găsi, reutiliza și citi corect. Exemplu: foaia „solicitări de azil” numără de fapt ucrainenii, în afară de iulie–august 2026; observatorul a văzut schimbarea în luna publicării. Cifrele de acces vin dintr-un model, nu din teste cu utilizatori; testul e gata, fără participanți. Scorul principal rămâne 47,2.

**„Simulatorul vostru are costuri inventate?”** Da, sunt ipotetice și declarate așa, cu intervale. Concluzia rezistă la 400 de extrageri de costuri: definițiile corecte (P1) apar în toate planurile optime.
