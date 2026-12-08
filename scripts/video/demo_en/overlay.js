(() => {
  const css = `#__cap{position:fixed;left:50%;bottom:30px;transform:translateX(-50%);max-width:1060px;width:max-content;
    background:rgba(10,30,32,.88);color:#fff;font:600 24px/1.4 'Public Sans',system-ui,Arial,sans-serif;padding:12px 24px;border-radius:14px;
    z-index:2147483647;text-align:center;box-shadow:0 6px 24px rgba(0,0,0,.28);transition:opacity .3s;pointer-events:none}
    #__cap:empty{opacity:0;padding:0}
    #__chap{position:fixed;left:20px;top:78px;background:#0C6A66;color:#fff;font:700 15px 'Public Sans',system-ui,Arial,sans-serif;
    padding:7px 15px;border-radius:999px;z-index:2147483647;pointer-events:none;letter-spacing:.03em;text-transform:uppercase}
    .__ping{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;border:3px solid #F2A541;
    z-index:2147483646;pointer-events:none;animation:__pg 1s ease-out forwards}
    @keyframes __pg{0%{transform:scale(.4);opacity:1}100%{transform:scale(1.6);opacity:0}}`;
  function mk() {
    if (document.getElementById('__cap')) return;
    const st = document.createElement('style'); st.textContent = css; document.documentElement.appendChild(st);
    const c = document.createElement('div'); c.id = '__cap'; document.documentElement.appendChild(c);
    const h = document.createElement('div'); h.id = '__chap'; document.documentElement.appendChild(h);
  }
  window.__cap = (t, ch) => { mk(); document.getElementById('__cap').textContent = t || '';
    const h = document.getElementById('__chap'); h.textContent = ch || ''; h.style.display = ch ? 'block' : 'none'; document.getElementById('__cap').style.display = t ? '' : 'none'; };
  window.__ping = (el) => { if (!el) return; const r = el.getBoundingClientRect(); const d = document.createElement('div');
    d.className = '__ping'; d.style.left = (r.left + r.width / 2) + 'px'; d.style.top = (r.top + r.height / 2) + 'px';
    document.documentElement.appendChild(d); setTimeout(() => d.remove(), 1100); };
  window.__scrollText = (t) => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n; while ((n = w.nextNode())) { if (n.textContent.includes(t) && n.parentElement.offsetParent !== null) {
      const y = n.parentElement.getBoundingClientRect().top + scrollY - 110; scrollTo({top: Math.max(0, y), behavior: 'smooth'}); return true; } } return false; };
  window.__slide = (id, to) => { const s = document.getElementById(id); const s1 = document.getElementById('lxRI1') || s; scrollTo({top: s1.getBoundingClientRect().top + scrollY - 190, behavior: 'smooth'});
    setTimeout(() => { __ping(s); let v = +s.value; const step = (to > v ? 1 : -1) * (+s.step || 0.1);
      const iv = setInterval(() => { v = Math.round((v + step) * 100) / 100; s.value = v; s.dispatchEvent(new Event('input', {bubbles: true}));
        s.dispatchEvent(new Event('change', {bubbles: true})); if ((step > 0 && v >= to) || (step < 0 && v <= to)) clearInterval(iv); }, 90); }, 1200); };
  window.__setSel = (id, val) => { const s = document.getElementById(id); __ping(s); s.value = val;
    s.dispatchEvent(new Event('input', {bubbles: true})); s.dispatchEvent(new Event('change', {bubbles: true})); };
  window.__pickCounty = (t) => { const s = document.getElementById('selJ'); const o = [...s.options].find(o => o.textContent.includes(t));
    if (o) __setSel('selJ', o.value); };
  window.__lang = (code) => { const b = [...document.querySelectorAll('header button, nav button, button')].find(b => b.textContent.trim() === code);
    if (b) { __ping(b); b.click(); } };
  window.__closeAI = () => { const p = document.querySelector('.sta-panel'); const b = p && p.querySelector('[aria-label="Close the assistant"]');
    if (p && b && p.getBoundingClientRect().height > 0 && getComputedStyle(p).visibility !== 'hidden') b.click(); };
  window.__glide = (px, ms) => { const y0 = scrollY, t0 = performance.now();
    const f = (t) => { const k = Math.min(1, (t - t0) / ms); const e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      scrollTo(0, y0 + px * e); if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  document.addEventListener('DOMContentLoaded', mk);
})();
