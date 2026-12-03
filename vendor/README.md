# Vendored libraries

Local copies of the libraries the decks and the print page used to load from a CDN, so the site works offline. Each file was downloaded from cdn.jsdelivr.net on 3 Dec 2026 and its SHA-256 checked against the jsDelivr package listing.

| File | Package | Licence |
|---|---|---|
| `d3-7.9.0.min.js` | d3 7.9.0 | ISC |
| `gsap-3.12.5.min.js` | gsap 3.12.5 | GreenSock standard licence |
| `marked-12.0.2.min.js` | marked 12.0.2 | MIT |
| `three-0.160.0.module.js` | three 0.160.0 | MIT |
| `reveal.js-5.1.0/` | reveal.js 5.1.0 (reveal.css, reveal.js, plugin/notes/notes.js) | MIT |

Web fonts still load from Google Fonts; offline, the pages fall back to system fonts.
