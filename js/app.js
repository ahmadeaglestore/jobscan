/* Home page: input, report, recent checks. */
(function () {
'use strict';
const { icon, esc, toast, copy, store, pct, VERDICT, paint } = UI, $ = id => document.getElementById(id), J = JobScan, C = JobScanCore;
const T = $('text'), U = $('url'), home = $('home'), report = $('report'); let kind = 'message', busy = false, seen = {}, run = 0;
const TXT = { link: ['Job link', 'Check this link', ''], job: ['Job description', 'Check this job', 'Paste the full job post here'], message: ['Message', 'Check this message', 'Paste the WhatsApp, SMS or email text here'] };
[['link', 'Job link'], ['job', 'Job post'], ['message', 'Message']].forEach(([k, t]) => $('t-' + k).innerHTML = icon(k) + t);

function pick(k, focus) {
  kind = k; document.querySelectorAll('[role=tab]').forEach(b => { const on = b.dataset.k === k; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; });
  $('field').setAttribute('aria-labelledby', 't-' + k); $('lab').textContent = TXT[k][0]; T.placeholder = TXT[k][2]; T.hidden = k === 'link'; U.hidden = k !== 'link'; T.rows = k === 'job' ? 8 : 5;
  $('lab').parentNode.htmlFor = k === 'link' ? 'url' : 'text'; if (!busy) $('go').textContent = TXT[k][1]; $('err').hidden = true; tick(); if (focus) (k === 'link' ? U : T).focus();
}
const value = () => (kind === 'link' ? U : T).value;
function tick() { const v = value(); $('clear').hidden = !v; $('count').textContent = kind !== 'link' && v ? v.trim().split(/\s+/).filter(Boolean).length + ' words' : ''; }
function put(v, k) { k = k || J.detect(v) || kind; pick(k); (k === 'link' ? U : T).value = v; tick(); }
document.querySelectorAll('[role=tab]').forEach((b, i, a) => { b.onclick = () => pick(b.dataset.k, true); b.onkeydown = e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { const n = a[(i + d + 3) % 3]; pick(n.dataset.k); n.focus(); } }; });
T.oninput = U.oninput = () => { $('err').hidden = true; tick(); };
/* a pasted link goes to the link tab by itself, a pasted text leaves it */
T.onpaste = U.onpaste = e => { const v = (e.clipboardData || {}).getData ? e.clipboardData.getData('text') : ''; if (!v || value().trim()) return; const d = J.detect(v); if ((d === 'link') !== (kind === 'link') || (kind === 'message' && d === 'job')) { e.preventDefault(); put(v.trim(), d); } };
$('paste').onclick = async () => { try { const v = await navigator.clipboard.readText(); if (v.trim()) put(v.trim()); else toast('The clipboard is empty'); } catch (e) { (kind === 'link' ? U : T).focus(); toast('Press Ctrl + V to paste'); } };
$('clear').onclick = () => { T.value = U.value = ''; tick(); (kind === 'link' ? U : T).focus(); };
const ex = w => () => { const l = SAMPLES[kind][w], k = kind + w; seen[k] = ((seen[k] ?? -1) + 1) % l.length; (kind === 'link' ? U : T).value = l[seen[k]]; $('err').hidden = true; tick(); };
$('badex').onclick = ex('bad'); $('goodex').onclick = ex('good');

/* ---------- running a check ---------- */
function fail(t) { $('err').textContent = t; $('err').hidden = false; (kind === 'link' ? U : T).focus(); }
$('form').onsubmit = e => { e.preventDefault(); check(value().trim(), kind); };
async function check(v, k, quiet) {
  if (busy) return; if (!v) return fail(k === 'link' ? 'Paste a link first.' : 'Paste the text first.');
  if (k !== 'link' && J.isLink(v)) { put(v, 'link'); k = 'link'; }
  if (k === 'link') { const l = J.findLinks(v); if (!J.isLink(v) && l.length === 1) v = l[0]; if (!J.isLink(v)) return fail('This does not look like a link. Example: https://company.com/jobs'); }
  else if (C.words(v).length < 4) return fail('This is too short to judge. Paste the whole message.');
  busy = true; $('go').disabled = true; $('go').innerHTML = '<span class="spin"></span>Checking'; const me = ++run; await paint();
  try {
    const r = k === 'link' ? J.checkLink(v) : J.checkText(v, { kind: k }); if (k !== 'link') r.kind = k; r.input = v; remember(r); show(r);
    if (k === 'link') deepen(r, me);
  } catch (err) { console.error(err); fail('Something went wrong with this text. Try again.'); }
  busy = false; $('go').disabled = false; $('go').textContent = TXT[kind][1];
}

/* ---------- link: ask the backend for the page and the age of the site ---------- */
const API = String(window.JOBSCAN_BACKEND || '').replace(/\/+$/, '');
async function get(path) { const c = new AbortController(), t = setTimeout(() => c.abort(), 65000); try { const r = await fetch(API + path, { signal: c.signal }), j = await r.json(); if (!j.ok) throw new Error(j.error || 'The page could not be read.'); return j; } finally { clearTimeout(t); } }
async function deepen(r, me) {
  if (!API || r.chat) { r.page = { state: r.chat ? 'none' : 'off' }; return show(r, true); }
  r.page = { state: 'wait' }; show(r, true);
  const [pg, age] = await Promise.allSettled([get('/read?url=' + encodeURIComponent(r.url)), r.known || C.FREE.has(r.reg) || r.short ? Promise.reject() : get('/domain?name=' + encodeURIComponent(r.reg))]);
  if (me !== run) return;
  if (age.status === 'fulfilled') { const d = age.value.days; r.age = d; r.checks.unshift(d < 90 ? { ok: false, t: 'This website is only ' + d + ' days old', why: 'Registered on ' + age.value.registered + '. Scam sites are usually new.' } : { ok: true, t: 'Website registered on ' + age.value.registered, why: d > 730 ? 'It has been online for ' + Math.floor(d / 365) + ' years.' : 'It is not brand new.' }); if (d < 90) r.p = Math.max(r.p, d < 30 ? .65 : .5); }
  if (pg.status === 'fulfilled') addPage(r, pg.value); else r.page = { state: 'fail', why: /abort|fetch|load|network/i.test(pg.reason.message) ? 'The page reader did not answer.' : pg.reason.message };
  r.band = J.band(r.p); remember(r, true); show(r, true);
}
function addPage(r, g) {
  if (g.url && C.regdom(C.strip(g.url)) !== r.reg) { const f = J.checkLink(g.url); r.checks.unshift({ ok: f.known ? null : false, t: 'It sends you to another website: ' + f.reg, why: 'That address has a risk of ' + pct(f.p) + '%.' }); r.p = r.short ? f.p : Math.max(r.p, f.p); r.known = f.known && r.short; }
  if ((g.asks_for || []).some(x => x !== 'password')) { r.checks.unshift({ ok: false, t: 'The page asks for private details: ' + g.asks_for.filter(x => x !== 'password').join(', '), why: 'A job application never needs this.' }); r.p = Math.max(r.p, .7); }
  if (C.words(g.text || '').length < 30) { r.page = { state: 'thin' }; return; }
  const t = J.checkText(g.text, { kind: 'job', skipLinks: true }); t.kind = 'job'; r.page = { state: 'read', title: g.title, company: g.company, own: g.own, check: t };
  r.p = Math.max(t.p, r.known ? Math.min(r.p, .08) : r.p);
}

/* ---------- report ---------- */
const colour = { scam: '#ff8a98', unsure: '#dbe5e0', ok: '#7df0bf' };
function ring(p, b) { const L = 2 * Math.PI * 88, n = pct(p); return `<svg class="ring" viewBox="0 0 200 200" role="img" aria-label="Risk ${n} percent"><circle cx="100" cy="100" r="88" fill="none" stroke="#ffffff26" stroke-width="16"/><circle class="val" cx="100" cy="100" r="88" fill="none" stroke="${colour[b]}" stroke-width="16" stroke-linecap="round" stroke-dasharray="${(L * n / 100).toFixed(0)} ${L.toFixed(0)}" transform="rotate(-90 100 100)"/><text x="100" y="114" text-anchor="middle" fill="#fff" style="font:800 58px var(--display)">${n}%</text><text x="100" y="142" text-anchor="middle" fill="#ffffffd0" style="font:500 17px var(--body)">risk</text></svg>`; }
const LEAD = {
  link: { scam: 'The address looks like links used for fraud.', unsure: 'The address alone does not give a clear answer.', ok: 'Nothing in the address looks like a scam link.' },
  job: { scam: 'This advert reads like known job scams.', unsure: 'Some parts look normal and some do not.', ok: 'The post reads like a normal hiring advert.' },
  message: { scam: 'This message reads like known scams.', unsure: 'Some parts look normal and some do not.', ok: 'Nothing in this message looks like a scam.' } };
const FLAGLEAD = { fee: 'Real employers do not ask you to pay.', secret: 'It wants private details that nobody should ask for.', money: 'It wants to move money through your account.', pay: 'The money promised is far too easy.', chat: 'It pulls you into a private chat.', secrecy: 'It offers a job through secret contacts.', noint: 'It hires without checking you.' };
const TODO = {
  scam: { link: ['Do not log in or enter card details', 'Open the company website from Google instead', 'Warn the person who sent it'], any: ['Do not send money, codes or documents', 'Block and report the sender', 'Warn the person who forwarded it'] },
  unsure: { link: ['Open the company website from Google instead', 'Read the page and paste its text here', 'Do not enter card details'], any: ['Call the company on the number from its own website', 'Ask for an interview at the office or by video', 'Do not pay anything before you start'] },
  ok: { link: ['Read the job text as well, not only the address', 'Check that the company really has this vacancy', 'Never pay a fee, even later'], any: ['Check that the sender is who they say they are', 'Apply from the official careers page', 'Never pay a fee, even later'] } };
const bar = (t, w, c, v) => `<div class="bar ${c}"><b>${esc(t)}</b><i><u style="width:${Math.max(3, Math.min(100, w)).toFixed(0)}%"></u></i><span>${v ?? ''}</span></div>`;
const row = c => `<div class="check ${c.ok === true ? 'y' : c.ok === null ? 'q' : ''}"><span class="ico">${icon(c.ok === true ? 'yes' : c.ok === null ? 'ask' : 'no', 24)}</span><div><b>${esc(c.t)}</b>${esc(c.why)}${c.quote ? `<q>${esc(c.quote.length > 180 ? c.quote.slice(0, 177) + '...' : c.quote)}</q>` : ''}</div></div>`;

/* colours the words of one text; short texts as a whole, long ones sentence by sentence */
const STOP = new Set('a an the is are was be been has have had to of in on at for and or with your you our we i my it this that will by from as us me they their do not no hai hain ka ki ke ko se mein par aur ho kar jo yeh woh aap'.split(' '));
const plainWord = t => !STOP.has(t.toLowerCase().replace(/[^\p{L}\p{N}$£€₹%]/gu, '')) && /[\p{L}\p{N}]/u.test(t);
function paintText(r) {
  const groups = [], good = r.band === 'ok'; let html = '';
  const piece = text => {
    const w = J.wordImpact(text), mx = Math.max(...w.map(x => Math.abs(x.d)), .5), s = good ? -1 : 1, on = w.map(x => /\S/.test(x.t) && s * x.d > Math.max(.22, mx * .24)); 
    /* small words are coloured only between two important ones */
    const ix = w.map((x, i) => /\S/.test(x.t) ? i : -1).filter(i => i >= 0); ix.forEach((i, k) => { if (on[i] && !plainWord(w[i].t)) on[i] = k > 0 && k < ix.length - 1 && on[ix[k - 1]] && on[ix[k + 1]] && plainWord(w[ix[k - 1]].t); }); let h = '', cur = null;
    const flush = () => { if (cur) { h += `<mark${good ? ' class="g"' : ''}>${esc(cur.t.trimEnd())}</mark>` + (cur.t.match(/\s+$/) || [''])[0]; groups.push(cur); cur = null; } };
    w.forEach((x, i) => { if (on[i]) { cur = cur || { t: '', d: 0 }; cur.t += x.t; cur.d += Math.abs(x.d); } else if (cur && !/\S/.test(x.t) && on[i + 1]) cur.t += x.t; else { flush(); h += esc(x.t); } }); flush(); return h;
  };
  if (r.words <= 90) html = piece(r.text);
  else {
    const hot = r.sentences.filter(s => good ? false : s.p >= .35).sort((a, b) => b.p - a.p).slice(0, 8); let left = r.text;
    const show = good ? r.sentences.slice().sort((a, b) => a.p - b.p).slice(0, 3) : hot;
    const spots = show.map(s => ({ s, i: left.indexOf(s.t) })).filter(x => x.i >= 0).sort((a, b) => a.i - b.i); let at = 0;
    for (const { s, i } of spots) { if (i < at) continue; html += esc(left.slice(at, i)) + (good ? piece(s.t) : `<span class="sus">${piece(s.t)}</span>`); at = i + s.t.length; }
    html += esc(left.slice(at));
  }
  const m = new Map(); groups.forEach(g => { const k = g.t.trim().replace(/^[^\p{L}\p{N}$£€₹]+|[^\p{L}\p{N}%]+$/gu, ''); if (k) m.set(k, (m.get(k) || 0) + g.d); });
  return { html, top: [...m].sort((a, b) => b[1] - a[1]).slice(0, 6) };
}
function textPart(r, title) {
  if (!r.painted) r.painted = paintText(r); const { html, top } = r.painted, mx = top.length ? top[0][1] : 1, good = r.band === 'ok';
  return `<section><h2>${title}</h2><div class="paper${r.kind === 'message' ? ' bubble' : ''}" tabindex="0">${html}</div></section>`
    + (top.length ? `<section><h2>Words that ${good ? 'lowered' : 'raised'} the risk</h2><div class="bars">${top.map(([t, d]) => bar(t.length > 46 ? t.slice(0, 44) + '...' : t, d / mx * 100, good ? 'g' : '')).join('')}</div></section>` : '')
    + (r.flags.length ? `<section><h2>Red flags found</h2><div class="checks">${r.flags.map(f => row({ ok: false, t: f.title, why: f.why, quote: r.words > 45 ? f.quote : '' })).join('')}</div></section>`
      : `<section><h2>Red flags</h2><div class="checks">${row(good ? { ok: true, t: 'None of the ten common red flags', why: 'No fee, no private details, no pressure.' } : { ok: null, t: 'No fixed red flag matched', why: 'The score comes from the wording as a whole.' })}</div></section>`)
    + `<section><h2>How the score was made</h2><div class="bars">${r.parts.map(p => bar(p.name, p.p * 100, p.p >= .65 ? '' : p.p >= .35 ? 'n' : 'g', pct(p.p) + '%')).join('')}</div><p class="soft" style="margin-top:14px">The highest risk counts, because one dangerous sentence is enough.</p></section>`
    + (r.links.length ? `<section><h2>Links inside the text</h2><div class="checks">${r.links.map(l => row({ ok: l.known ? true : l.p >= .65 ? false : null, t: l.host + (l.path && l.path.length > 1 ? '/...' : ''), why: l.chat ? 'Opens a private chat, so the address says nothing.' : l.known ? 'A well-known website.' : 'Risk of the address: ' + pct(l.p) + '%.' })).join('')}</div></section>` : '')
    + (r.language ? `<p class="why">This text is mostly in another script. The model reads English and Roman Urdu, so do not trust this score.</p>` : '');
}
function linkPart(r) {
  let h = esc(r.host);
  if (r.band === 'scam' && !r.known) { /* colour the parts of the name that pushed the score up most */
    const seg = []; r.chars.forEach(c => { if (/[.-]/.test(c.t) || !seg.length || seg[seg.length - 1].cut) seg.push({ t: c.t, d: c.d, n: 1, cut: /[.-]/.test(c.t) }); else { const l = seg[seg.length - 1]; l.t += c.t; l.d += c.d; l.n++; } });
    const mx = Math.max(...seg.filter(x => !x.cut).map(x => x.d), .01); h = seg.map(x => !x.cut && x.d > mx * .4 ? `<mark>${esc(x.t)}</mark>` : esc(x.t)).join('');
  }
  const g = r.page || {}, ask = (t, w) => `<section id="more"><h2>${t}</h2><p style="margin-bottom:14px">${w}</p><form class="drop" id="pageform"><label for="pagetext" style="font-weight:600">Text of the page</label><textarea id="pagetext" style="min-height:130px" placeholder="Open the page, copy the job text and paste it here"></textarea><div><button class="btn" type="submit">Add to the check</button></div></form></section>`;
  return `<section><h2>The address</h2><div class="addr">${h}<span class="soft">${esc(r.path.length > 90 ? r.path.slice(0, 88) + '...' : r.path)}</span></div><div class="checks">${r.checks.map(row).join('')}</div></section>`
    + (g.state === 'wait' ? '<section><h2>The job on that page</h2><div class="paper scan" role="status">Opening the page. The first check of the day can take up to a minute.</div></section>' : '')
    + (g.state === 'off' ? ask('Check the job on that page too', 'Only the address was checked. Paste the job text and the model reads it as well.') : '')
    + (g.state === 'fail' || g.state === 'thin' ? ask('The page could not be read', esc(g.why || 'It shows almost no text to a program.') + ' Copy the job text and paste it here.') : '')
    + (g.state === 'read' ? textPart(g.check, 'The job on that page') : '');
}
function show(r, keep) {
  const b = r.band = J.band(r.p), text = r.kind === 'link' ? (r.page && r.page.state === 'read' ? r.page.check : null) : r, f = text && text.band !== 'ok' && text.flags.length ? text.flags[0].id : '';
  const lead = b !== 'ok' && FLAGLEAD[f] ? FLAGLEAD[f] : r.kind === 'link' && text && b === 'ok' ? 'The address and the job text both look normal.' : LEAD[r.kind][b], y = scrollY;
  report.innerHTML = `<div class="wrap result" style="max-width:none"><aside class="side ${b}">${ring(r.p, b)}<h1>${VERDICT[r.kind][b]}</h1><p>${lead}</p><div><h2>${b === 'ok' ? 'Before you apply' : 'What to do now'}</h2><ul>${TODO[b][r.kind === 'link' ? 'link' : 'any'].map(x => `<li>${x}</li>`).join('')}</ul></div></aside>
  <div class="main">${r.kind === 'link' ? linkPart(r) : textPart(r, r.kind === 'job' ? 'The job post' : 'The message')}
  <div class="row"><button class="btn" id="again">Check another</button><button class="btn ghost" id="cp">Copy report</button>${b !== 'ok' ? '<button class="btn ghost" id="warn">Warn a friend</button>' : ''}${b !== 'ok' ? '<a class="btn ghost" href="learn.html">See all red flags</a>' : ''}</div></div></div>`;
  home.hidden = true; report.hidden = false; document.title = pct(r.p) + '% risk, JobScan';
  if (!keep) { scrollTo(0, 0); report.focus({ preventScroll: true }); if (location.hash !== '#report') history.pushState({ r: 1 }, '', '#report'); } else scrollTo(0, y);
  $('again').onclick = () => { back(); if (location.hash) history.replaceState(null, '', location.pathname + location.search); T.value = U.value = ''; tick(); (kind === 'link' ? U : T).focus(); };
  $('cp').onclick = () => copy(plain(r, lead)); if ($('warn')) $('warn').onclick = () => open('https://wa.me/?text=' + encodeURIComponent('Careful, this looks like a job scam (' + pct(r.p) + '% risk). ' + lead + ' Do not send money or codes.'), '_blank', 'noopener');
  const pf = $('pageform'); if (pf) pf.onsubmit = e => { e.preventDefault(); const v = $('pagetext').value.trim(); if (C.words(v).length < 4) return toast('Paste the job text first'); addPage(r, { text: C.words(v).length < 30 ? v + '\n'.repeat(1) : v, own: true }); if (r.page.state === 'thin') { const t = J.checkText(v, { skipLinks: true }); r.page = { state: 'read', check: t }; r.p = Math.max(t.p, r.known ? .02 : r.p); } remember(r, true); show(r); };
}
function plain(r, lead) {
  const t = r.kind === 'link' ? (r.page && r.page.check) : r, bad = (r.checks || []).filter(c => c.ok === false).map(c => '- ' + c.t).concat(t ? t.flags.map(f => '- ' + f.title) : []);
  return `JobScan report\nResult: ${VERDICT[r.kind][r.band]} (${pct(r.p)}% risk)\n${lead}\n${bad.length ? 'Found:\n' + bad.join('\n') + '\n' : ''}\nChecked ${r.kind}:\n${r.input.slice(0, 600)}${r.input.length > 600 ? '...' : ''}\n\nA score is a warning, not proof.`;
}
function back() { run++; report.hidden = true; report.innerHTML = ''; home.hidden = false; document.title = 'JobScan: is this job real or a scam?'; recent(); }
addEventListener('popstate', () => { if (location.hash !== '#report') back(); else if (report.hidden) history.replaceState(null, '', location.pathname); });

/* ---------- recent checks, kept on this device only ---------- */
function remember(r, again) { let l = store.get('recent', []); l = l.filter(x => x.v !== r.input); l.unshift({ v: r.input.slice(0, 6000), k: r.kind, p: r.p }); store.set('recent', l.slice(0, 8)); }
function recent() {
  const l = store.get('recent', []); $('recentsec').hidden = !l.length;
  $('recent').innerHTML = l.map((x, i) => { const b = J.band(x.p); return `<button type="button" data-i="${i}"><b class="${{ scam: 'r', unsure: 'n', ok: 'g' }[b]}">${pct(x.p)}%</b><span>${esc(x.v.replace(/\s+/g, ' ').slice(0, 160))}</span><span class="soft">${VERDICT[x.k][b]}</span></button>`; }).join('');
  $('recent').querySelectorAll('button').forEach(b => b.onclick = () => { const x = l[b.dataset.i]; put(x.v, x.k); check(x.v, x.k); });
}
$('wipe').onclick = () => { store.set('recent', []); recent(); };

/* ---------- example strip: real scores, worked out on this page ---------- */
function strip() {
  const E = [['link', SAMPLES.link.bad[1]], ['message', SAMPLES.message.bad[0]], ['job', SAMPLES.job.good[0]]];
  $('io').innerHTML = E.map(([k, v], i) => { const r = k === 'link' ? J.checkLink(v) : J.checkText(v), why = k === 'link' ? 'Uses a brand name on another site' : r.band === 'ok' ? 'Clear role, skills and a normal process' : r.flags.slice(0, 2).map(f => f.title).join('. '); const s = v.replace(/\s+/g, ' ');
    return `<button type="button" data-i="${i}"><span class="in">${icon(k, 26)}<span><b>${TXT[k][0]}</b>${esc(s.length > 130 ? s.slice(0, 127) + '...' : s)}</span></span><span class="out ${r.band === 'ok' ? 'isgood' : 'isbad'}"><b>${pct(r.p)}%</b><span><b style="display:block;font-size:19px">${VERDICT[k][r.band]}</b>${esc(why)}</span></span></button>`; }).join('');
  $('io').querySelectorAll('button').forEach(b => b.onclick = () => { const [k, v] = E[b.dataset.i]; put(v, k); check(v, k); });
}
pick('message'); if (location.hash) history.replaceState(null, '', location.pathname + location.search);
requestAnimationFrame(() => setTimeout(() => { try { strip(); recent(); $('go').disabled = false; $('go').textContent = TXT[kind][1]; const q = new URLSearchParams(location.search).get('text'); if (q) { put(q); check(q, kind); } } catch (e) { console.error(e); fail('The models could not start in this browser. Please update it and try again.'); } }, 0));
if (API) document.querySelector('.hero .note').textContent = 'Texts stay on your device. Only a link is sent to our page reader, which opens it for you.';
if (API) fetch(API + '/health').catch(() => {});   // wakes the free server early
})();
