# Testul cu utilizatori: cum îl organizați (o pagină)

**Ce dovedește:** că oamenii găsesc mai greu cifrele pe site-urile oficiale decât ar trebui. Exact afirmația proiectului: datele există, dar nu „ajung acasă”.

**Ce e deja gata:** pagina `validare/utilizatori.html` (14 sarcini, consimțământ, cod anonim, cronometru, salvare automată). Nu trebuie construit nimic.

## Înainte (o dată, 10 minute)

1. Doi oameni din echipă fac sarcina **Q** din laborator: verifică răspunsurile corecte ale celor 14 sarcini. Dacă o cheie e greșită, o corectăm înainte de primul participant.
2. Porniți serverul: `python validare/server.py`, apoi deschideți `http://localhost:8770/validare/utilizatori.html`. Pagina publică de pe GitHub nu salvează răspunsurile pe server; acolo participantul descarcă la final fișierul JSON și vi-l trimite.
3. Faceți o rulare de probă și bifați „This is a trial run”.

## Participanții (5–10)

- Oameni care **nu** au lucrat la proiect: un jurnalist, cineva de la un ONG, un student, un funcționar și, dacă se poate, o persoană refugiată sau strămutată.
- Fiecare bifează ce îl descrie, fără nume și fără e-mail.
- Cam 30–60 de minute de persoană.

## În timpul testului

- **Nu ajutați.** Dacă participantul cere ajutor, el bifează „I asked for help”, iar voi nu îi spuneți unde e cifra.
- Nu explicați proiectul înainte; doar „căutați cum ați căuta în mod normal”.
- „Informația nu e disponibilă” poate fi răspunsul corect.

## După

- Răspunsurile sunt în `validare/adnotari/utilizator_<cod>.json` (nu intră în git).
- Rulați `python data/team4/analysis/incnav_x/retrieval.py`: dă rata de succes, răspunsurile corecte, erorile de interpretare, abandonurile și timpul median.
- Îmi dați rezultatul și îl trec în documente și în pitch, cu numărul exact de participanți.

**De spus juriului cinstit:** câți participanți, cine erau (pe categorii) și că eșantionul e mic și nereprezentativ.
