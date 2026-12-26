/* Check many items: pasted lines or a CSV / text file. */
(function () {
'use strict';
const { esc, save, pct, VERDICT, paint, icon } = UI, $ = id => document.getElementById(id), J = JobScan; let R = [], filter = 'all', stop = false, going = false; const MAX = 1000;
/* small CSV reader: quotes, commas and line breaks inside quotes */
function csv(t, d) { const o = []; let r = [], f = '', q = false; for (let i = 0; i < t.length; i++) { const c = t[i]; if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; } else if (c === '"' && !f) q = true; else if (c === d) { r.push(f); f = ''; } else if (c === '\n' || c === '\r') { if (c === '\r' && t[i + 1] === '\n') i++; r.push(f); o.push(r); r = []; f = ''; } else f += c; } if (f || r.length) { r.push(f); o.push(r); } return o.filter(x => x.some(y => y.trim())); }
function fromFile(name, t) {
  t = t.replace(/^\ufeff/, ''); if (!/\.(csv|tsv)$/i.test(name)) return t.split(/\r?\n/);
  const rows = csv(t, /\.tsv$/i.test(name) || (t.split('\n')[0].includes('\t') && !t.split('\n')[0].includes(',')) ? '\t' : ','); if (!rows.length) return [];
  const w = Math.max(...rows.map(r => r.length)), head = rows[0].map(x => x.trim().toLowerCase()), named = head.findIndex(h => /^(text|message|messages|sms|description|job.?description|link|url|body|content|v2)$/.test(h));
  let c = named; if (c < 0) { let best = -1; for (let i = 0; i < w; i++) { const a = rows.reduce((s, r) => s + (r[i] || '').length, 0); if (a > best) { best = a; c = i; } } }
  return rows.slice(named >= 0 ? 1 : 0).map(r => r[c] || '');
}
function fail(t) { $('err').textContent = t; $('err').hidden = !t; }
async function go(items) {
  items = items.map(x => x.trim()).filter(Boolean); if (!items.length) return fail('Add at least one line first.'); fail(items.length > MAX ? `Only the first ${MAX} of ${items.length} items are checked.` : ''); items = items.slice(0, MAX);
  R = []; going = true; stop = false; $('out').hidden = false; $('rows').innerHTML = ''; $('run').textContent = 'Stop'; let t = performance.now();
  for (const v of items) { if (stop) break; const link = J.isLink(v), r = link ? J.checkLink(v) : J.checkText(v), short = !link && r.tooShort; const bad = link ? r.checks.find(c => c.ok === false && /^Uses the name/.test(c.t)) || r.checks.filter(c => c.ok === false).pop() : r.flags[0];
    R.push({ v, kind: r.kind, p: r.p, band: short ? 'unsure' : r.band, why: short ? 'Too short to judge' : r.band === 'ok' ? '' : bad ? (bad.title || bad.t) : link ? 'Pattern of the address' : 'Wording' }); if (performance.now() - t > 60) { $('sum').textContent = `Checked ${R.length} of ${items.length}`; await paint(); t = performance.now(); } }
  going = false; $('run').textContent = 'Check all'; draw();
}
function draw() {
  const n = b => R.filter(r => r.band === b).length; $('sum').textContent = `${n('scam')} of ${R.length} look like scams`;
  const L = R.filter(r => filter === 'all' || r.band === filter); if (filter !== 'all') L.sort((a, b) => b.p - a.p);
  $('rows').innerHTML = L.map(r => `<tr><td class="num"><b style="font:800 22px var(--display)" class="${{ scam: 'r', unsure: 'n', ok: 'g' }[r.band]}">${pct(r.p)}%</b></td><td><span class="pill ${r.band}">${{ scam: 'Scam', unsure: 'Not sure', ok: 'Genuine' }[r.band]}</span></td><td style="min-width:280px;overflow-wrap:anywhere">${esc(r.v.length > 220 ? r.v.slice(0, 217) + '...' : r.v)}</td><td style="min-width:170px">${esc(r.why)}</td></tr>`).join('') || '<tr><td colspan="4" class="soft">Nothing in this group.</td></tr>';
}
$('run').onclick = () => { if (going) { stop = true; return; } go($('lines').value.split('\n')); };
$('filter').onclick = e => { const b = e.target.closest('button'); if (!b) return; filter = b.dataset.f; $('filter').querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b)); draw(); };
/* a cell that starts with = + - @ could run as a formula in Excel, so it gets a quote in front */
const cell = s => { s = String(s); if (/^[=+\-@\t]/.test(s)) s = "'" + s; return '"' + s.replace(/"/g, '""') + '"'; };
$('csv').onclick = () => save('jobscan-results.csv', '\ufeff' + [['risk_percent', 'result', 'reason', 'text']].concat(R.map(r => [pct(r.p), { scam: 'Scam', unsure: 'Not sure', ok: 'Genuine' }[r.band], r.why, r.v])).map(r => r.map(cell).join(',')).join('\r\n'));
const read = async f => { if (!f) return; if (f.size > 8e6) return fail('This file is too big. The limit is 8 MB.'); const L = fromFile(f.name, await f.text()).map(x => x.replace(/\s*\n\s*/g, ' ').trim()).filter(Boolean); if (!L.length) return fail('No text was found in this file.'); $('lines').value = L.slice(0, MAX).join('\n'); go(L); };
$('file').onchange = e => { read(e.target.files[0]); e.target.value = ''; }; $('filelab').onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); $('file').click(); } };
const D = $('drop'); ['dragenter', 'dragover'].forEach(n => D.addEventListener(n, e => { e.preventDefault(); D.classList.add('over'); })); ['dragleave', 'drop'].forEach(n => D.addEventListener(n, e => { e.preventDefault(); D.classList.remove('over'); })); D.addEventListener('drop', e => read(e.dataTransfer.files[0]));
$('demo').onclick = () => { $('lines').value = ['Your interview for the accountant post is on Monday at 10 am. Please bring your CV.', 'Earn 4000 daily by liking videos. Pay 500 to activate your account. Message on Telegram.', 'https://www.linkedin.com/jobs/view/4012345678', 'http://amazon-hr-verify.top/login', 'Dubai visa ready, no interview. Send 25000 advance to our agent.', 'Aap ka parcel kal deliver ho jaye ga.', 'Sirf 2000 fees jama karwayen aur sarkari naukri pakki.', 'Kal meeting 3 baje hai, waqt par aa jana.'].join('\n'); fail(''); };
$('run').disabled = false; $('run').textContent = 'Check all';
})();
