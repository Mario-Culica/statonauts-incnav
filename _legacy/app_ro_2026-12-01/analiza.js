'use strict';
(() => {
 const $=s=>document.querySelector(s);
 const cards=[...document.querySelectorAll('.analysis-card')];
 const normalize=value=>value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
 function filter(){const query=normalize($('#analysisSearch').value.trim());let count=0;cards.forEach(card=>{card.hidden=!normalize(card.textContent).includes(query);if(!card.hidden)count++});document.querySelectorAll('.module-section').forEach(section=>section.hidden=![...section.querySelectorAll('.analysis-card')].some(card=>!card.hidden));$('#analysisCount').textContent=`${count} din ${cards.length} module`;$('#analysisEmpty').hidden=count!==0}
 $('#analysisSearch').addEventListener('input',filter);$('#clearAnalysis').addEventListener('click',()=>{$('#analysisSearch').value='';filter()});
 function updateTests(){const alpha=Number($('#testAlpha').value),only=$('#onlySignificant').checked;let visible=0;document.querySelectorAll('[data-test]').forEach(row=>{const withdrawn=row.dataset.withdrawn==='true',significant=Number(row.dataset.adjusted)<alpha;row.hidden=only&&(!significant||withdrawn);if(!row.hidden)visible++;const cell=row.querySelector('.test-verdict');const base=withdrawn?'Retrasă · nu se interpretează':significant?'Respinge H₀':'Nu respinge H₀';cell.textContent=(row.dataset.audit&&significant&&!withdrawn)?row.dataset.audit:base;cell.classList.toggle('significant',significant&&!withdrawn);cell.classList.toggle('withdrawn',withdrawn)});$('#testCount').textContent=`${visible} din 8 teste afișate`}
 $('#testAlpha').addEventListener('change',updateTests);$('#onlySignificant').addEventListener('change',updateTests);updateTests();
 const links=[...document.querySelectorAll('.report-sidebar nav a')];const observer=new IntersectionObserver(entries=>{const active=entries.find(e=>e.isIntersecting);if(!active)return;links.forEach(link=>{const selected=link.hash==='#'+active.target.id;link.classList.toggle('active',selected);if(selected)link.setAttribute('aria-current','location');else link.removeAttribute('aria-current')})},{rootMargin:'-5% 0px -75% 0px'});document.querySelectorAll('.report-section').forEach(s=>observer.observe(s));
 // Keep the original static charts directly downloadable and usable without JavaScript.
})();
