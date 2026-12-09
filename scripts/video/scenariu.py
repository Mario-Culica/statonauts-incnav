# Scenariul turului video al aplicației Statonauts (pentru cineva care o vede prima dată).
# Fiecare scenă: capitol (eticheta din colț), pagina și o listă de pași (text subtitrare/narațiune + acțiune pe pagină).
# Cifrele sunt cele din aplicație (verificate pe 28.11.2026); nu se inventează nimic aici.
# ISTORIC: cifrele de mai jos (49,8) au fost înlocuite. Videoul final (scripts/video_final) nu folosește acest fișier.
# Cifrele curente: 47,2; I1 77,5 · I2 39,6 · I3 24,4; interval 90% 31,3–67,6.

SCENE = [
    ("Bun venit", "index.html", [
        ("Bun venit la Statonauts. În câteva minute îți arătăm ce face această aplicație și cum o folosești.", None),
        ("Proiectul a fost făcut pentru UNHCR Datathon 2026, în cadrul inițiativei IncNav, pe dimensiunea Data Dissemination, adică diseminarea datelor.", None),
        ("Întrebarea noastră e simplă: poate cineva din România să afle, din surse oficiale, câți refugiați, solicitanți de azil și apatrizi trăiesc aici și ce știm despre ei?", ("scroll", 260)),
    ]),
    ("Scorul României", "index.html", [
        ("Răspunsul îl rezumăm într-un singur scor, de la 0 la 100. România obține 49,8, adică „scăzut”, chiar la limita cu „ridicat”.", ("find", "Un scor.")),
        ("Scorul vine din 3 indicatori: disponibilitate și găsire, 58,4; format deschis și documentat, 45,2; actualitate și detaliu, 48,4.", None),
        ("Fiecare indicator are componente măsurabile, numite D1 până la D7. Intervalul de sensibilitate este 52,8 – 58,8, deci rezultatul e prudent, nu exact.", None),
    ]),
    ("De ce nu e mai mare", "index.html", [
        ("De ce nu e scorul mai mare? Diagnosticul arată că datele există, dar ajung la public mai ales prin Eurostat și UNHCR, nu prin canalele naționale.", ("find", "Dar nu acasă")),
        ("Pe aceleași 13 statistici, canalul național obține 48, iar cel internațional 66. În plus, 0 din 7 statistici naționale sunt disponibile în ucraineană sau engleză.", None),
    ]),
    ("Ce ne spun dovezile", "index.html", [
        ("Mai jos sunt constatările principale. De exemplu: fișierul IGI cu cererile de azil acoperă, fără să spună, doar o parte din solicitanți.", ("find", "Publicat nu înseamnă")),
        ("Dacă îl citești ca total, în 2025 subestimezi cererile cu aproximativ 97 la sută. Iar pentru apatrizi apar două cifre, 61 și 297, pentru că măsoară concepte diferite.", ("scroll", 380)),
    ]),
    ("Exploratorul: harta", "explorator.html", [
        ("Acum Exploratorul. Aici poți răsfoi datele singur, fără să știi programare.", None),
        ("Harta României arată, pe județe, ce se poate afla. Alegem, de exemplu, județul Cluj.", ("find_id", "harta")),
        ("", ("select_county", "Cluj")),
        ("Panoul de lângă hartă arată ce date publice există pentru județul ales. Poți schimba stratul hărții: de exemplu, permisele de protecție temporară raportate de UNHCR.", ("click", "#lyP")),
        ("Sau apatrizii din recensământul din 2021.", ("click", "#lyS")),
    ]),
    ("Exploratorul: statisticile de bază", "explorator.html", [
        ("Coșul de statistici de bază conține cele șase statistici pe care le căutăm la fiecare sursă: cereri de azil, decizii, cereri în așteptare, refugiați, protecție temporară și apatrizi.", ("find_id", "cos")),
        ("Pentru fiecare, vezi unde e publicată și în ce format: tabel deschis, PDF sau deloc.", ("scroll", 420)),
    ]),
    ("Protecția datelor", "explorator.html", [
        ("Un principiu important este „do no harm”: statisticile nu trebuie să permită identificarea unei persoane.", ("find_id", "protectie")),
        ("Harta de căldură arată unde apar celule mici, cu mai puțin de 5 persoane, publicate fără protecție. De aceea scorul nu răsplătește publicarea cu orice preț.", ("scroll", 360)),
    ]),
    ("31 de țări europene", "explorator.html", [
        ("Aceeași metodă rulează automat și pe 31 de țări din Uniunea Europeană și Spațiul Economic European, pe portalurile lor de date deschise.", ("find_id", "ue")),
        ("Asta arată că abordarea nu e făcută doar pentru România: se poate repeta în orice țară.", ("scroll", 400)),
    ]),
    ("Laboratorul: profilul", "laborator.html", [
        ("Laboratorul Statonauts adună analiza și scorul într-un singur loc.", None),
        ("Aici vezi cei 3 indicatori și cele 7 componente. La fiecare, butonul „Cum se calculează” explică exact regula folosită.", ("find_id", "profil")),
        ("O regulă importantă: actualitatea, D3, nu poate depăși disponibilitatea, D1. Este regula ODIN, folosită și pentru indicatorul ONU 17.18.1, și ne împiedică să umflăm scorul.", ("scroll", 420)),
    ]),
    ("Graficul principal", "laborator.html", [
        ("Acesta e graficul central al analizei: cererile de azil pe lună, din fișierul IGI, comparate cu Eurostat.", ("find_id", "serii")),
        ("În 20 din 22 de luni, fișierul IGI se potrivește cu cererile cetățenilor ucraineni, nu cu totalul. Doar în iulie și august 2026 urmează totalul.", None),
        ("Fișierul nu spune nicăieri ce acoperă. Asta e o problemă de metadate, nu de calitatea datelor.", ("scroll", 300)),
    ]),
    ("Simulatorul", "laborator.html", [
        ("Simulatorul răspunde la întrebarea: ce se schimbă dacă instituțiile publică mai bine datele pe care le au deja?", ("find_id", "simulator")),
        ("Bifăm prima intervenție: publicarea stocului de beneficiari de protecție internațională. Scorul crește imediat.", ("check", "#fixList input[data-fix='2']")),
        ("Apoi publicarea lunară a cererilor de azil în așteptare.", ("check", "#fixList input[data-fix='3']")),
        ("Cu toate cele 14 intervenții, scorul ajunge la 100. Toate sunt pași de publicare, fără să fie numărată din nou nicio persoană.", ("click", "#allFixes")),
        ("", ("wait", 1.5)),
    ]),
    ("Analiza completă", "analiza.html", [
        ("Pagina Analiza completă adună toate testele statistice, graficele și limitele lor, cu dovezile la vedere.", None),
    ]),
    ("Testele statistice", "analiza.html", [
        ("Acesta este tabelul tuturor testelor statistice: opt teste, cu valoarea p înainte și după corecția Holm pentru teste multiple.", ("find_id", "teste")),
        ("Corecția Holm contează: când faci mai multe teste deodată, unele ies „semnificative” din întâmplare. Holm ridică ștacheta pentru fiecare.", ("js", "document.querySelector('#teste tbody tr').style.outline='3px solid #B4361B'")),
        ("Primul rând este testul central. McNemar arată că în 20 din 22 de luni fișierul IGI urmează cererile ucrainenilor, nu totalul. După Holm, p este 0,0003.", None),
        ("Nu toate ipotezele au rezistat. Regularitatea publicării, H3b, nu mai e semnificativă după Holm, iar H6 a fost retrasă. Le arătăm deschis, nu le ascundem.", ("js", "document.querySelector('#teste tbody tr').style.outline='';[...document.querySelectorAll('#teste tbody tr')].slice(4,5).concat([...document.querySelectorAll('#teste tbody tr')].slice(7)).forEach(r=>r.style.outline='3px solid #B4361B')")),
        ("Poți alege pragul și poți păstra doar testele semnificative.", ("click", "#onlySignificant")),
        ("", ("wait", 2)),
        ("Fiecare ipoteză are și o fișă proprie: întrebarea, metoda, rezultatul, limitele și graficul.", ("js", "document.querySelectorAll('#teste tbody tr').forEach(r=>r.style.outline='');const c=document.getElementById('onlySignificant');c.click();document.getElementById('h1').scrollIntoView({behavior:'smooth',block:'start'})")),
        ("", ("scroll", 550)),
        ("Mai jos urmează analiza exploratorie, modelele de machine learning, analiza textului și testele de robustețe.", ("find_id", "eda")),
    ]),
    ("Propunerile", "politici.html", [
        ("Pagina Propuneri transformă analiza în pași concreți: cine trebuie să facă ce și ce câștig aduce fiecare pas.", None),
        ("Fazele arată drumul de la 49,8 la 88,8, apoi la 97,1 și, în final, la 100.", ("find_id", "faze")),
        ("Fiecare propunere are instituția responsabilă, efortul și beneficiarii. De exemplu, unul din cinci beneficiari de protecție temporară este copil.", ("find_id", "propuneri")),
    ]),
    ("Metodologia", "metodologie.html", [
        ("Metodologia explică definițiile înainte de scor: ce populații urmărim, după recomandările EGRISS, și ce reguli de numărare folosim.", None),
        ("Fiecare prag e etichetat ca standard, convenție sau judecată, ca să fie clar ce e ales de noi și ce e impus de standarde.", ("find_id", "reguli")),
        ("Tot aici sunt sursele alternative pe care le-am verificat, de la UNHCR la date administrative.", ("find_id", "surse-alternative")),
    ]),
    ("Pilotul internațional", "pilot.html", [
        ("Am aplicat aceleași reguli și în Bulgaria și Polonia. Pagina recalculează scorurile acum, cu același motor.", None),
        ("Bulgaria obține 53,4, iar Polonia 76,5. Codarea celor două țări e încă preliminară: a fost făcută cu asistență AI și urmează să fie verificată de un om.", ("find_id", "plTab")),
        ("Diferențele vin din ce publică țările, nu din ce produc: toate trei trimit aceleași date la Eurostat.", ("scroll", 400)),
    ]),
    ("Reproducerea", "reproducere.html", [
        ("Nu trebuie să ne crezi pe cuvânt. Pagina Reproducere refă calculul în browserul tău, fără nicio instalare.", None),
        ("Verifică scorul, indicatorii, simularea Monte Carlo și amprentele digitale ale fișierelor.", ("find_id", "rpList")),
        ("", ("wait", 2)),
    ]),
    ("Sursele", "surse.html", [
        ("Biblioteca de surse reunește 333 de dovezi: fiecare cifră are o sursă, un format și o stare de acces.", None),
        ("Poți căuta orice, de exemplu „Eurostat”, și vezi imediat ce documente susțin constatarea.", ("type", "#evidenceSearch", "Eurostat")),
        ("", ("wait", 1.5)),
    ]),
    ("Asistentul", "index.html", [
        ("În colțul din dreapta jos este asistentul Statonauts. Răspunde la întrebări folosind doar datele verificate din proiect.", ("assistant_open", None)),
        ("Îl întrebăm, de exemplu, care este scorul României.", ("assistant_ask", "Care este scorul României?")),
        ("", ("wait", 3)),
    ]),
    ("Pe scurt", "index.html", [
        ("Pe scurt: datele despre refugiați și apatrizi există în România, dar se văd mai ales în afara țării.", ("js", "document.querySelector('.sta-panel')&&document.querySelector('.sta-launch').click();window.scrollTo({top:0,behavior:'smooth'})")),
        ("Statonauts măsoară cât de bine sunt publicate, arată de ce și ce se poate îmbunătăți, iar fiecare cifră poate fi verificată. Mulțumim!", None),
    ]),
]
