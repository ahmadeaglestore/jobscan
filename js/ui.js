/* Shared page parts: header, footer, icons, small helpers. */
(function () {
'use strict';
const I = { link: '<path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1.500 1.500M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1.500-1.500"/>', job: '<path d="M6 3h8l5 5v13H6zM14 3v5h5M9 13h7M9 17h5"/>', message: '<path d="M4 5h16v11H11l-5 4v-4H4z"/>', yes: '<path d="m6 12.500 4 4 8-9"/>', no: '<path d="m7 7 10 10M17 7 7 17"/>', ask: '<path d="M9 9a3 3 0 1 1 4 2.800c-.7.4-1 .9-1 1.700M12 17.500v.01"/>', menu: '<path d="M4 7h16M4 12h16M4 17h16"/>' };
const icon = (k, s) => `<svg width="${s || 22}" height="${s || 22}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none">${I[k]}</svg>`;
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const LOGO = '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><path d="M4 11V4h7M23 4h7v7M30 23v7h-7M11 30H4v-7" fill="none" stroke="#59d9a2" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M4 17h26" stroke="#e8304a" stroke-width="3" stroke-linecap="round"/></svg>';
const PAGES = [['index.html', 'Check a job'], ['bulk.html', 'Check many'], ['learn.html', 'Red flags'], ['quiz.html', 'Quiz'], ['how.html', 'How it works']];
const here = location.pathname.split('/').pop() || 'index.html';
document.getElementById('top').innerHTML = `<a class="skip" href="#content">Skip to content</a><header class="top"><div class="wrap"><a class="logo" href="index.html">${LOGO}JobScan</a>
<button class="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav">${icon('menu', 26)}</button><nav class="nav" id="nav">${PAGES.map(([h, t]) => `<a href="${h}"${h === here ? ' aria-current="page"' : ''}>${t}</a>`).join('')}</nav></div></header>`;
document.getElementById('foot').outerHTML = '<footer class="foot"><div class="wrap"><span>JobScan, a machine learning project</span><span>A score is a warning, not proof. Always verify the company yourself.</span></div></footer>';
const m = document.querySelector('.menu'), n = document.getElementById('nav');
m.onclick = () => m.setAttribute('aria-expanded', n.classList.toggle('open'));
let tm; function toast(t) { let e = document.querySelector('.toast'); if (!e) { e = document.createElement('div'); e.className = 'toast'; e.setAttribute('role', 'status'); document.body.append(e); } e.textContent = t; clearTimeout(tm); tm = setTimeout(() => e.remove(), 2400); }
async function copy(t) { try { await navigator.clipboard.writeText(t); } catch (e) { const a = document.createElement('textarea'); a.value = t; document.body.append(a); a.select(); document.execCommand('copy'); a.remove(); } toast('Copied'); }
function save(name, text, type) { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: type || 'text/csv' })); a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }
const store = { get(k, d) { try { return JSON.parse(localStorage.getItem('jobscan.' + k)) ?? d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem('jobscan.' + k, JSON.stringify(v)); } catch (e) { /* private mode */ } } };
const pct = p => Math.min(99, Math.max(1, Math.round(p * 100)));
const VERDICT = { message: { scam: 'Very likely a scam', unsure: 'Not sure, check first', ok: 'Looks genuine' }, job: { scam: 'Very likely a scam', unsure: 'Not sure, check first', ok: 'Looks genuine' }, link: { scam: 'High risk link', unsure: 'Not sure, check first', ok: 'Looks safe' } };
window.UI = { icon, esc, toast, copy, save, store, pct, VERDICT, paint: () => new Promise(r => requestAnimationFrame(() => setTimeout(r, 0))) };
})();
