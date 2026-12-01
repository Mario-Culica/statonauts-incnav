# Variante de robustețe (recenzia din 29.11.2026)

Generat de `variante_recenzent.py`. **Scorul principal nu se schimbă:** România 49,8 (media celor 7 componente). Variantele de mai jos sunt analize de sensibilitate. Bulgaria și Polonia au codare preliminară, asistată de AI, în curs de verificare umană.

## D3 pe statistică (D3*) față de D3 plafonat

| Statistică | Disponibilă | Scor actualitate | Notă |
|---|---|---|---|
| S1 | da | 1.0 | seria lunară data.gov.ro: întârziere mediană 14 zile, 24/24 luni publicate |
| S2 | da | — | publicată, actualitate nemăsurată (evaluare anuală PDF) |
| S3 | nu | 0 | nepublicată național, deci 0 |
| S4 | nu | 0 | nepublicată național, deci 0 |
| S5 | da | 1.0 | seria lunară data.gov.ro: întârziere mediană 14 zile, 24/24 luni publicate |
| S6 | da | — | publicată, actualitate nemăsurată (recensământ 2021) |

D3 brut 100.0 · D3 plafonat (folosit) 66.7 · D3*: necunoscut = 0: 33.3 · necunoscut = 0,5: 50.0 · necunoscut = 1: 66.7

Scorul dimensiunii cu D3*: necunoscut = 0: 45.1 · necunoscut = 0,5: 47.5 · necunoscut = 1: 49.8. Plafonul min(D3, D1) = 66.7 coincide cu limita superioară a lui D3* (necunoscut = 1). Limita inferioară este 33.3. Scorul dimensiunii rămâne între 45.1 și 49.8. Scorul principal este deci capătul optimist: presupune că cele două serii necronometrate (S2, S6) sunt la fel de actuale ca seriile lunare. Dacă nu sunt, scorul scade până la 45.1.

## D2 împărțit

| Țara | D2a citibil de mașină | D2b complet | D2 actual | Scor cu 8 componente |
|---|---|---|---|---|
| RO | 50.0 (3/6) | 0.0 (0/6) | 25.0 | 46.7 |
| BG | 33.3 (2/6) | 33.3 (2/6) | 33.3 | 50.9 |
| PL | 83.3 (5/6) | 66.7 (4/6) | 75.0 | 76.3 |

D2 actual = media celor două, (D2a + D2b) / 2. Împărțirea nu schimbă D2. Schimbă doar ponderea, dacă cele două devin componente separate.

### Licența de reutilizare (D2c)

România, pe statistică structurată: S1 da (data.gov.ro, CC-BY-4.0) · S5 da (data.gov.ro, CC-BY-4.0) · S6 neverificat (site-ul INS, licență neverificată). D2c = 66.7–100.0 (după cum se dovedește licența INS).

Bulgaria: cod la nivel de țară „no” → 0.0 · Polonia: „partial” → 50.0 (preliminar, nu pe statistică).

Formatul deschis nu garantează dreptul de reutilizare. D2c raportează ce parte din statisticile structurate are o licență deschisă declarată. Licența intră deja în D5 (un element din 7), deci D2c e o verificare, nu o componentă nouă.

## D6: acoperire și reper comun

| Țara | D6 actual | Verificări | Statistici verificate | D6 reper comun (3) | Scor | D6 doar azil (2) | Scor |
|---|---|---|---|---|---|---|---|
| RO | 46.2 | 13 | 3 din 6 (S1, S5, S6) | 50.0 | 50.4 | 75.0 | 54.0 |
| BG | 87.5 | 8 | 4 din 6 (S1, S2, S5, S6) | 66.7 | 50.4 | 100.0 | 55.2 |
| PL | 80.6 | 9 | 4 din 6 (S1, S2, S5, S6) | 66.7 | 74.6 | 100.0 | 79.3 |

Reper comun: cereri de azil 2024, cereri de azil 2025, apatrizi la recensământul 2021 vs UNHCR; aceleași trei verificări în fiecare țară. Cu reperul comun, România și Bulgaria ajung la același scor, deci ordinea dintre ele depinde de verificările de coerență numărate. Polonia rămâne prima.

**Comparabilitate conceptuală:** Verificarea apatrizilor (recensământ vs UNHCR) nu compară același concept: recensământul numără persoanele care s-au declarat fără cetățenie la data recensământului; cifra UNHCR (Refugee Data Finder) vine din altă sursă, cu altă definiție, iar în toate cele trei țări perechea e codată „concepte diferite” (la România, C12). Regula D6 dă 0 pentru „concepte diferite”, deci verificarea notează lipsa unei definiții reconciliate publicate, nu o eroare de calcul. De aceea raportăm și reperul doar cu cele două verificări de azil, unde conceptul (cereri depuse, Eurostat migr_asyappctza) este același.

## D7 neutru instituțional

| Țara | D7 actual | D7 fără „INS publică” | Scor |
|---|---|---|---|
| RO | 50.0 | 50.0 | 49.8 |
| BG | 50.0 | 50.0 | 53.4 |
| PL | 75.0 | 80.0 | 77.3 |

## Ponderi și reguli de agregare

Ponderi efective în media celor 7: I1 2/7, I2 3/7, I3 2/7. Sunt o alegere normativă: fiecare componentă contează la fel, deci indicatorul cu mai multe componente contează mai mult.

| Țara | Media 7 (principal) | Media celor 3 indicatori | Geometrică 7 | Geometrică 3 | Minimul indicatorilor |
|---|---|---|---|---|---|
| RO | 49.8 | 50.7 | 46.9 | 50.4 | 45.2 |
| BG | 53.4 | 53.2 | 51.3 | 53.2 | 50.0 |
| PL | 76.5 | 76.3 | 76.1 | 76.2 | 71.6 |

Ordinea țărilor: aceeași la toate regulile (PL > BG > RO).

## D4: statistică × defalcare (România)

| Statistică | Sursă | Sex | Vârstă | Cetățenie | Loc | Dizabilitate | Scor | Celule < 5 neprotejate |
|---|---|---|---|---|---|---|---|---|
| S1 | IGI data.gov.ro, foaia CA (doar cetățeni ucraineni) | da | parțial | nu | nu | nu | 30.0 | da |
| S2 | doar PDF (evaluarea anuală IGI) | — | — | — | — | — | 0 | — |
| S3 | nepublicat național | — | — | — | — | — | 0 | — |
| S4 | nepublicat național | — | — | — | — | — | 0 | — |
| S5 | IGI data.gov.ro, foaia PT | da | parțial | nu | nu | nu | 30.0 | nu, în fișierul verificat |
| S6 | INS, recensământ 2021, tabelul 1.18 | da | nu | nu se aplică | da | nu | 50.0 | neverificat |

D4 la nivel de țară (folosit): 30.0 · matrice, toate 6 statisticile: 18.3 · matrice, doar cele publicate structurat: 36.7.

Se codează doar statisticile publicate structurat (nivel ≥ 2). Cetățenia nu se aplică apatrizilor. „Vârstă” = parțial dacă clasele nu sunt cele Eurostat. Celulele sub 5 nerotunjite sunt un semnal do no harm, separat de scor.

**Constatare:** Tabelul 1.18 din recensământ dă apatrizii pe macroregiuni, regiuni și județe. Codul la nivel de țară are loc = nu. Diferența intră la verificarea umană (itemul E-D4-loc). Codul de bază nu se schimbă până atunci.
