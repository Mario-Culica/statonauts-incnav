# IncNav-X · documentația API (generată automat din docstring-uri)

Generată de `incnav_x/gen_api.py`. Fiecare modul, cu funcțiile publice și descrierea lor.

## `adversarial.py`
IncNav-X · III. Adversarial Dissemination Audit.

- `comp_v21(T)`: v2.1 (istoric): aceeași formulă, fără acoperire (cov și publicarea completă separată ignorate).
- `baselines(T)`
- `measure(T)`
- `A(name, f, kind, note)`
- `verdict(d)`: manipulare: scorul crește cu peste 1 punct, iar utilitatea modelată nu crește; divergență: idem, dar e o îmbunătățire reală
- `run_attacks(c, base, label)`
- `counterexample_search(c, iters, seed)`: Căutare automată (hill climbing cu reporniri) a modificărilor de cod care cresc S fără să crească U (G = ΔS − ΔU maxim).
- `per_indicator(rows)`
- `main()`

## `benchmarks.py`
IncNav-X · benchmark cu trei seturi separate: dezvoltare (România), validare (Bulgaria), test final (Polonia).

- `load_ro()`
- `load_pilot(c)`
- `noisy(x, rng, sd)`
- `make_case(D, kind, rng)`: Întoarce (seria națională lunară de cereri, eticheta, adevărul), plus seria națională PT.
- `det_membership(case, warm)`: Regula de apartenență (observator / KG R3), walk-forward: în fiecare lună, pe ce referință stă seria națională.
- `detect(case, use_reference)`: Întoarce (problemă detectată?, tip, prima lună semnalată).
- `baseline_numeric(case)`
- `wilson(k, n, z)`
- `evaluate(D, seeds, reps, use_reference, fn)`
- `main()`

## `core.py`
IncNav-X · nucleul comun (contractul dintre module).

- `L(p)`: Cale absolută cu prefixul pentru căi lungi pe Windows (proiectul depășește MAX_PATH).
- `rd()`
- `write(name, obj)`
- `sha(obj)`
- `engine()`: Funcțiile de la nivelul modulului din metodologie_v2.py (comp, fx, d6, refresh_t, ...), fără calculele lungi (MC, Sobol).
- `codes()`
- `country(c)`
- `score(T)`
- `apply_fixes(T, ids)`: Intervențiile 1–18 (numerotarea din metodologie_v2.fx), aplicate în ordinea indicilor, ca în aplicație.
- `prep(T)`: Copie a stării cu actualitatea recalculată din întârziere și regularitate (refresh_t), ca în scor: U și S văd aceeași stare.
- `risk_flag(T, s, n)`: Cerința de confidențialitate: o defalcare sensibilă publicată „da” (nu „protected”) pe o statistică de flux lunar.
- `task_space(T, users)`: Toate sarcinile (statistică × nevoie × utilizator) aplicabile pentru țara T. O nevoie de defalcare 'n/a' nu e o sarcină.
- `stage_values(T, s, n, u, users, lang_ok)`: Probabilitatea (în sensul unei medii pe dovezi, NU calibrată pe oameni) de trecere a fiecărei etape, condiționat de etapele anterioare.
- `task_success(T, users, lang_ok)`: U(T): media, pe toate sarcinile, a produsului etapelor (model conjunctiv, necompensator). Plus pierderile pe etape.
- `effective_inclusion(T, users)`: Lanțul A → F → R → C, cu probabilități condiționate empirice pe spațiul sarcinilor (nu presupune independența etapelor):

## `digital_twin.py`
IncNav-X · V. Statistical Dissemination Digital Twin (prototip: simulator de scenarii, nu un geamăn digital calibrat).

- `risk(T, sdc)`: Indice IPOTETIC de risc de dezvăluire: ponderea defalcărilor sensibile publicate fără protecție, pe statisticile de flux lunar
- `eval_mask(m)`
- `enumerate_all(c, procs)`
- `shapley(v, n)`: Shapley exact: φ_i = Σ_{S ⊆ N∖{i}} |S|!(n−|S|−1)!/n! · (v(S ∪ {i}) − v(S)); v e un tablou indexat după masca de biți.
- `banzhaf_interaction(v, n)`: Interacțiunea medie (Banzhaf) a perechii (i, j) pe toate contextele: media lui v(S∪ij) − v(S∪i) − v(S∪j) + v(S). > 0 sinergie, < 0 redundanță.
- `dependencies(v, n, tol)`: i depinde de j dacă i nu aduce nimic când j lipsește, dar aduce când j e prezent (pe media contextelor).
- `costs(draw, rng)`
- `plan_cost(masks, c)`
- `pareto(x_cost, y, z)`
- `main()`

## `integrate.py`
IncNav-X · integrarea: ciclul Observe → Understand → Measure → Validate → Optimize → Monitor, ablațiile și rezumatul pentru aplicație.

- `run(mod)`
- `res(n)`
- `detection_matrix()`
- `main(argv)`

## `international.py`
IncNav-X · validarea internațională.

- `items(tip, js)`
- `unhcr_reference()`
- `main()`

## `invisibility.py`
IncNav-X · II. Statistical Invisibility Index.

- `kg_flags()`: Alertele semantice ale grafului, pe statistică (folosite la tipurile 4 și 10).
- `cell(T, stare, s, n, u, flags, users)`: Vizibilitatea pe fiecare tip, pentru o sarcină. Valori None = necunoscut (intră cu limite).
- `index(c, T)`
- `inclusion_gap(c)`: Statistical Inclusion Gap: disponibilitate nominală → acoperire → acces efectiv → interpretare corectă.
- `persons_uncovered()`: Doar unde există un numitor populațional valid (Eurostat sau UNHCR pentru aceeași populație și perioadă).
- `added_value(n, seed)`: Aduce SII informație peste scorul v2.2? Pe stări obținute din codurile reale ale României prin subseturi aleatoare de intervenții:
- `population_heatmap(c)`: Populație × tip: deficitul mediu pe sarcinile fiecărei populații (refugiați, solicitanți, protecție temporară, apatrizi, IDP unde există).
- `sensitivity(c)`: Sensibilitate și stabilitate: valoarea unui cod „parțial” (0,25 / 0,5 / 0,75), eliminarea câte unui profil și a câte unei statistici.
- `alt_aggregates()`: Utilitatea agregatelor alternative, pe datele Eurostat arhivate (cereri lunare pe cetățenie, România, 2025):
- `main()`

## `knowledge_graph.py`
IncNav-X · I. Statistical Knowledge Graph.

- `claim(cid, value, concept, period, publisher, producer, source, declared, geo, loc, round_rule, conf, status, note, published, version)`
- `build()`
- `rel(a, b, t, w, rule, why, ev)`
- `diff_pct(a, b)`
- `interval_gap(a, b)`: Distanța relativă dintre intervalele de incertitudine (0 dacă se suprapun): propagă rotunjirea Eurostat.
- `classify(a, b)`: Regulile R1, R4, R5, R8, R9 pentru o pereche declarată ca fiind „aceeași cifră” într-o sursă și în alta.
- `naive(a, b)`: Baseline: comparare numerică simplă, fără concepte (aceeași statistică și an; > 5% = contradicție).
- `infer(C, gt)`
- `metrics(pairs, key)`
- `other_countries()`: Test pe țări pe care regulile nu au fost dezvoltate: perechile D6 ale Bulgariei și Poloniei (același concept).
- `jsonld(C, E)`: Export interoperabil minim: PROV-O (proveniență), SKOS (concepte), DCAT (surse); vocabulare W3C, fără infrastructură grea.
- `validate_shape(C)`: Verificarea formei (echivalentul SHACL de mai sus, executat în Python, fără motor RDF).
- `by_id(C, k)`
- `main()`

## `observatory.py`
IncNav-X · VI. Continuous Statistical Observatory.

- `fetch(url, tries)`: curl (data.gov.ro respinge TLS-ul din urllib); 3 încercări cu backoff exponențial.
- `schema_of(js)`
- `last_obs()`
- `collect()`
- `robust_z(hist, x)`
- `walk_forward(series, warm)`: Semnalul: log((CA+1)/(UA+1)) și log((CA+1)/(total+1)). Foaia CA „urmărește” fie ucrainenii, fie totalul.
- `evaluate(det, truth_months, months_all, warm)`
- `retro()`
- `main(mode)`

## `observatory_ext.py`
IncNav-X · VI. Observatory, extensia.

- `log(ev)`
- `conf()`
- `head(url)`
- `due(src, prev, C, force)`
- `collect_ext(force)`: Execuție incrementală: o sursă se verifică doar dacă a trecut intervalul din configurare (sau --force).
- `eurostat_checks()`: Perioade lipsă și valori modificate între observațiile Eurostat din registru (revizii).
- `ewma(sig, warm, lam, L)`
- `bocpd(sig, hazard, sd, warm)`: BOCPD gaussian cu varianța cunoscută (Adams și MacKay 2007): semnalează t dacă P(run length = 0 | date până la t) > 0,5.
- `iforest(sig, warm)`
- `retro_ext()`
- `snapshot(label)`
- `evaluate_at(date)`: Refă evaluarea la o dată istorică: cel mai recent instantaneu ≤ dată, cu verificarea hash-urilor, și observațiile registrului ≤ dată.
- `verify_plan(plan, before, after)`: Bucla Monitor: pentru fiecare intervenție din plan, s-a văzut efectiv în codurile noi? Și cât s-au schimbat S și U?
- `main(argv)`

## `retrieval.py`
IncNav-X · IV. User-Centric Statistical Retrieval.

- `check(task, ans)`: Verificarea automată a unui răspuns (pentru User Testing Lab). Întoarce corect / greșit / interpretare_prudentă.
- `items(c, js)`
- `dcg(g)`
- `portal_eval(k)`
- `kaplan_meier(times, events)`: S(t) = Π_{t_i ≤ t} (1 − d_i / n_i). events: 1 = găsit, 0 = abandon sau timp maxim depășit (cenzurat).
- `users()`
- `med(x)`
- `quart(x)`
- `main()`

## `twin_ext.py`
IncNav-X · V. Digital Twin, extensia: modelul sistemului instituțional, pârghii noi, constrângeri, cost de oportunitate,
scenarii suplimentare, distribuții și tabelele pentru Bulgaria și Polonia.

- `inst(i)`
- `kind(i)`
- `cost(i)`
- `apply(T, plan)`
- `U_of(T)`
- `system_graph(c)`
- `shapley_perm(base, levers, n_perm, seed)`: Shapley prin eșantionarea permutărilor (Castro et al. 2009): φ_i = media contribuției marginale a lui i în ordinea aleatoare; eroarea standard raportată.
- `local_search(base, levers, B, starts, seed, cap, months)`: Optim aproximativ cu buget (și opțional capacitate și timp): pornire greedy după U/cost + căutare locală (adaugă, scoate, schimbă).
- `main()`
- `dt_apply(plan)`

## `validation_items.py`
IncNav-X · itemii pentru Human Validation Lab (sarcinile noi K, I, O, Q).

- `fmt(x)`
- `write(t, items, ref)`
- `main()`

## `validation_items_ext.py`
IncNav-X · itemi suplimentari pentru Human Validation Lab:
  X · auditul adversarial (e corect verdictul automat? e realist scenariul pentru România?);
  Z · Data Production (e statistica produsă, adică transmisă la Eurostat?), pentru România, Bulgaria, Polonia;
  M · Meaningful Participation (documentul descrie o consultare cu persoane strămutate sau cu organizații conduse de ele?);
  plus: pagina, tabelul și linkul pentru itemii K și exerciții de calibrare în plus pentru K, I, O, Q.
Codurile automate apar doar după blocare; la M nu există cod automat (rezultatul se compară doar între adnotatori).

- `rd(n)`
- `wr(n, x)`
- `main()`
