# Simularea întrebărilor de la juriu (20 de minute)

**Cum:** cineva din afara echipei alege întrebările la întâmplare. Fiecare răspuns are **cel mult 30 de secunde**, cronometrat. Cine pune întrebarea notează: răspuns complet (2), parțial (1), ezitant sau greșit (0). Repetați întrebările cu 0 până ajung la 2.

**Regula:** cifra întâi, apoi motivul, apoi limita. Fără „cred că”.

| # | Întrebarea juriului | Răspunsul de 30 de secunde |
|---|---|---|
| 1 | De ce a scăzut și apoi a crescut scorul României? | Am înăsprit metoda (acoperirea populației, pragurile pe periodicitate), deci 35,5. Apoi am verificat fiecare cod pe sursa oficială și am găsit două publicări ratate: apatrizii în INS TEMPO și stocul de protecție într-un comunicat IGI, deci 42,5. Verificarea umană din 6 decembrie a găsit și link-ul „Date deschise” de pe pagina IGI: 45,8. Toate versiunile sunt în CHANGELOG. |
| 2 | Ponderile egale nu sunt arbitrare? | Nu avem dovezi pentru altele; ODIN și SPI folosesc tot medii neponderate. Am testat: ponderile explică cam 90% din incertitudine, dar România rămâne „scăzut” la orice regulă de agregare, iar Polonia rămâne prima; România și Bulgaria își schimbă locul după regulă, deci nu le ordonăm. |
| 3 | De ce pragurile 25/50/75? | Sunt convenții IncNav, declarate ca atare, necalibrate. De aceea raportăm direct probabilitatea de a trece de 50: 0,34 pentru România. |
| 4 | Cât de sigur e scorul? | Intervalul 90% e 29,8–66,3; singura valoare necunoscută mișcă scorul doar între 44,0 și 47,7. Încrederea e mare pentru categorie, mai mică pentru valoarea exactă. |
| 5 | Cine a verificat codarea? | Un singur codor uman, plus un audit al surselor asistat de AI, declarat. Recodarea umană oarbă e planificată și formularul e gata în aplicație. *(Dacă e făcută până atunci: spuneți kappa.)* |
| 6 | Cu ce diferă de Data Production? | Production întreabă dacă statistica există; noi întrebăm dacă una existentă e publicată utilizabil. Exemplu: cererile în curs ajung la Eurostat, dar nu sunt publicate în România. |
| 7 | Răsplătiți publicarea celulelor mici? | Scorul singur ar putea, cu până la +5; de aceea protecția e un semnal separat, afișat lângă fiecare scor, iar suprimarea justificată nu e penalizată niciodată. |
| 8 | Cum stă România față de Bulgaria și Polonia? | Polonia, 68,3, e peste ambele în orice scenariu. România (45,8) și Bulgaria (43,0) sunt practic la egalitate, deci nu le ordonăm. |
| 9 | Ați folosit AI? | Da, pentru asistență la codare și pentru auditul surselor, declarat peste tot. Fiecare cod are dovada atașată, iar deciziile le-am verificat noi pe sursa oficială. |
| 10 | Care e cea mai mare slăbiciune? | Codarea are un singur om până acum. Am construit instrumentul care rezolvă asta: fișa, formularul și calculul kappa. |
