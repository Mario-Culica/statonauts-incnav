# Simularea întrebărilor de la juriu (20 de minute)

**Cum:** cineva din afara echipei alege întrebările la întâmplare. Fiecare răspuns are **cel mult 30 de secunde**, cronometrat. Cine pune întrebarea notează: răspuns complet (2), parțial (1), ezitant sau greșit (0). Repetați întrebările cu 0 până ajung la 2.

**Regula:** cifra întâi, apoi motivul, apoi limita. Fără „cred că”.

| # | Întrebarea juriului | Răspunsul de 30 de secunde |
|---|---|---|
| 1 | De ce a scăzut și apoi a crescut scorul României? | Am înăsprit metoda (acoperirea populației, pragurile pe periodicitate), deci 35,5. Apoi am verificat fiecare cod pe sursa oficială și am găsit două publicări ratate: apatrizii în INS TEMPO și stocul de protecție într-un comunicat IGI, deci 42,5. Verificarea umană din 6 decembrie a găsit și link-ul „Date deschise” de pe pagina IGI: 47,2. Toate versiunile sunt în CHANGELOG. |
| 2 | Ponderile egale nu sunt arbitrare? | Nu avem dovezi pentru altele; ODIN și SPI folosesc tot medii neponderate. Am testat: pentru România ponderile explică cam 80% din incertitudine, dar România rămâne „scăzut” la orice regulă de agregare, iar ordinea Polonia, Bulgaria, România nu se schimbă. |
| 3 | De ce pragurile 25/50/75? | Sunt convenții IncNav, declarate ca atare, necalibrate. De aceea raportăm direct probabilitatea de a trece de 50: 0,38 pentru România. |
| 4 | Cât de sigur e scorul? | Intervalul 90% e 31,3–67,6; cele șase coduri pe care oamenii nu le-au putut stabili mută scorul între 42,1 și 55,4. Categoria „scăzut” e cea mai probabilă (62% din ponderări), dar nu sigură; valoarea exactă e și mai puțin sigură. |
| 5 | Cine a verificat codarea? | Doi membri ai echipei au recodat orb toate codurile, propuse inițial cu asistență AI: acord 71% (κ 0,65) pe componentele D1–D7, 56% (κ 0,50) pe codurile pe statistică, 56% (κ 0,49) pe Bulgaria și Polonia. Toate dezacordurile au fost adjudecate la sursă pe 8 decembrie 2026. |
| 6 | Cu ce diferă de Data Production? | Production întreabă dacă statistica există; noi întrebăm dacă una existentă e publicată utilizabil. Exemplu: cererile în curs ajung la Eurostat, dar nu sunt publicate în România. |
| 7 | Răsplătiți publicarea celulelor mici? | Scorul singur ar putea, cu până la +5; de aceea protecția e un semnal separat, afișat lângă fiecare scor, iar suprimarea justificată nu e penalizată niciodată. |
| 8 | Cum stă România față de Bulgaria și Polonia? | Polonia (74,1) e peste ambele în practic toate scenariile (99,8% față de Bulgaria). Bulgaria (55,0) e înaintea României (47,2) la toate regulile de agregare, dar diferența nu e sigură: −7,5, interval 90% de la −17,6 la 5,4; România iese peste Bulgaria în 16% din scenarii. |
| 9 | Ați folosit AI? | Da, pentru asistență la codare și pentru auditul surselor, declarat peste tot. Fiecare cod are dovada atașată, iar deciziile le-am verificat noi pe sursa oficială. |
| 10 | Care e cea mai mare slăbiciune? | Codarea are un singur om până acum. Am construit instrumentul care rezolvă asta: fișa, formularul și calculul kappa. |
