/* JobScan engine: runs the three trained models inside the browser.
   The text steps are the same as in training/feats_text.py, scan.py and feats_url.py. */
(function (root) {
'use strict';
const M = root.JS_MODELS;
const sig = x => 1 / (1 + Math.exp(-x));

/* ---------- loading ---------- */
function b64(s) { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer; }
const cache = {};
function model(name) {
  if (cache[name]) return cache[name];
  const m = M[name], v = m.v.split('\n'), map = new Map(); v.forEach((t, i) => map.set(t, i));
  const I = new Int16Array(b64(m.i)), W = new Int16Array(b64(m.w));
  return cache[name] = { map, v, nw: m.nw, b: m.b, cal: m.c, idf: Float32Array.from(I, x => x * m.si), w: Float32Array.from(W, x => x * m.sw) };
}

/* ---------- text cleaning ---------- */
const SHORT = '(?:bit\\.ly|tinyurl\\.com|cutt\\.ly|t\\.co|is\\.gd|rb\\.gy|shorturl\\.at|goo\\.gl|ow\\.ly|rebrand\\.ly|s\\.id|tiny\\.cc)';
const TLD = '(?:com|net|org|pk|co|io|top|xyz|online|site|info|biz|click|shop|live|vip|club|link|app|me|uk|in|us|ly|gd|gl|de|ca|au|gov|edu|work|store|website|space|icu|cc|ru|cn)';
const CUR = '(?:rs|pkr|inr|usd|aed|gbp|eur|aud|cad|sar|myr|ngn|rupees?|rupay|rupaye|rupiya|dollars?|pounds?|euros?|dirhams?|riyals?|peso|usdt|bucks)';
const HTTP = '(?:https?:?\\s*/{1,2}\\s*)?';
const RX = [
  ['#email_\\w+#|[\\w.+-]+@(?:gmail|yahoo|hotmail|outlook|live|aol|ymail|protonmail|mail|icloud)\\.[a-z.]+', ' xfreemail xemail '],
  ['[\\w.+-]+@[\\w-]+\\.[a-z][a-z.]+', ' xemail '],
  ['#url_\\w+#', ' xurl '], ['#phone_\\w+#', ' xphone '],
  [HTTP + '(?:api\\.)?\\bwa\\s?\\.\\s?me\\b\\s?/?\\s?\\S*|chat\\.whatsapp\\.com/\\S+', ' whatsapp xchat '],
  [HTTP + '\\bt\\.me/\\S*', ' telegram xchat '],
  [HTTP + SHORT + '(?:/\\S*)?', ' xshort xurl '],
  ['https?:?\\s*/{1,2}\\s*\\S+|www\\.\\S+|\\b[a-z0-9-]+(?:\\.[a-z0-9-]+)*\\.' + TLD + '\\b(?:/\\S*)?', ' xurl '],
  ['(?<!\\S)@[a-z]\\w{3,}', ' xhandle '],
  ['(?:\\brs\\.?|\\bpkr\\.?|\\binr\\.?|\\busd|\\baed|\\baud|[$£€₹])\\s?\\d[\\d,.]*\\d?(?:\\s?(?:k|lakhs?|lacs?|crores?|hazar|m)\\b)?(?:\\s?/-)?', ' xmoney '],
  ['\\b\\d[\\d,.]*\\s?(?:k|lakhs?|lacs?|crores?|hazar)?\\s?(?:' + CUR + '\\b|/-|[$£€₹])', ' xmoney '],
  ['\\b\\d[\\d,.]*\\s?(?:lakhs?|lacs?|crores?|hazar)\\b', ' xmoney '],
  ['\\+?\\d[\\d\\s()-]{8,}\\d', ' xphone '],
  ['\\d+(?:[.,]\\d+)*\\s?%', ' xpercent '],
  ['\\d+(?:[.,:]\\d+)*', ' xnum ']
].map(([p, r]) => [new RegExp(p, 'g'), r]);
const HOM = {}; [...'аеорсухіјѕԁοаν'].forEach((c, i) => HOM[c] = 'aeopcyxijsdoav'[i]);
const BE = { is: 'be', are: 'be', am: 'be', was: 'be', were: 'be', been: 'be', being: 'be', im: 'i be', youre: 'you be', has: 'have', had: 'have', does: 'do', did: 'do', done: 'do', pls: 'please', plz: 'please', u: 'you', ur: 'your', r: 'be', youve: 'you have', thats: 'that be', its: 'it be', whats: 'what be', ive: 'i have', made: 'make', paid: 'pay', sent: 'send', won: 'win', got: 'get', gave: 'give', bought: 'buy', sold: 'sell', earned: 'earn', chosen: 'choose', an: 'a' };
const SPECIAL = new Set(['xfreemail', 'xemail', 'xurl', 'xphone', 'xchat', 'xshort', 'xhandle', 'xmoney', 'xpercent', 'xnum']);
function stem(w) {
  if (Object.prototype.hasOwnProperty.call(BE, w)) return BE[w];
  if (w.length < 5 || w[0] === 'x') return (w.length === 4 && w[3] === 's' && !'sui'.includes(w[2])) ? w.slice(0, 3) : w;
  if (w.endsWith('ies')) return w.slice(0, -3) + 'y';
  if (w.endsWith('sses')) return w.slice(0, -2);
  let cut = false;
  for (const s of ['ing', 'ed']) {
    if (w.endsWith(s) && w.length - s.length >= 3 && /[aeiouy]/.test(w.slice(0, -s.length))) {
      w = w.slice(0, -s.length);
      if (w.length > 3 && w[w.length - 1] === w[w.length - 2] && !'lsz'.includes(w[w.length - 1])) w = w.slice(0, -1);
      cut = true; break;
    }
  }
  if (!cut && w[w.length - 1] === 's' && !'su'.includes(w[w.length - 2])) w = w.slice(0, -1);
  if (w.length > 4 && w[w.length - 1] === 'e') w = w.slice(0, -1);
  return w;
}
function clean(t) {
  t = String(t).normalize('NFKC').replace(/[\u200b-\u200f\ufeff\u00ad]/g, '');
  t = t.replace(/\bX{1,}\b|X{2,}/g, m => '9'.repeat(m.length)).toLowerCase().replace(/[а-яіјѕԁον]/g, c => HOM[c] || c);
  t = t.replace(/&amp;/g, '&').replace(/&nbsp;/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>');
  for (const [a, b] of RX) t = t.replace(a, b);
  if (/['’]/.test(t)) t = t.replace(/\b([a-z]+) ?n[’'` ]?t\b/g, '$1nt');
  return t.replace(/[’'`]/g, '');
}
function words(t) {
  const o = [];
  for (const w of clean(t).match(/\p{L}+|!!+/gu) || []) {
    if (w[0] === '!') { o.push('!!'); continue; }
    if (w.length > 24) continue;
    o.push(...stem(w).split(' '));
  }
  return o;
}
const wordFeats = ws => ws.concat(ws.slice(1).map((b, i) => ws[i] + ' ' + b));
function charFeats(ws) {
  const o = [];
  for (const w of ws) {
    if (SPECIAL.has(w)) continue;
    const s = '<' + w + '>';
    for (let n = 3; n <= 5; n++) for (let i = 0; i + n <= s.length; i++) o.push('~' + s.slice(i, i + n));
  }
  return o;
}
/* score one block of features: TF-IDF, scaled to length 1, times the learned weights */
function block(m, feats) {
  const c = new Map(); let k;
  for (const f of feats) if ((k = m.map.get(f)) !== undefined) c.set(k, (c.get(k) || 0) + 1);
  let n = 0, s = 0; for (const [i, tf] of c) { const v = (1 + Math.log(tf)) * m.idf[i]; n += v * v; s += v * m.w[i]; }
  return n ? s / Math.sqrt(n) : 0;
}
function textScore(name, t) {
  const m = model(name), ws = words(t);
  let z = m.b + block(m, wordFeats(ws)); if (name === 'msg') z += block(m, charFeats(ws));
  return sig(m.cal[0] * z + m.cal[1]);
}

/* ---------- neural network: word vectors -> filters of 1 to 5 words -> strongest match -> decision ---------- */
let NET; function net() {
  if (NET) return NET; const m = M.net, un = ([d, s, shape]) => ({ a: Float32Array.from(new Int16Array(b64(d)), x => x * s), shape });
  const map = new Map(); m.v.split('\n').forEach((w, i) => map.set(w, i + 2));
  const roman = new Map(m.roman.split('|').map(x => { const i = x.indexOf(':'); return [x.slice(0, i), x.slice(i + 1).split(' ')]; }));
  return NET = { map, d: m.d, e: Float32Array.from(new Int8Array(b64(m.e)), x => x / 127), conv: m.conv.map(c => { const [W, B] = c.map(un), [F, D, k] = W.shape, a = new Float32Array(W.a.length); for (let f = 0; f < F; f++) for (let d = 0; d < D; d++) for (let j = 0; j < k; j++) a[(f * k + j) * D + d] = W.a[(f * D + d) * k + j]; return [{ a, shape: W.shape }, B]; }), h: m.h.map(un), o: m.o.map(un), roman, mark: new Set(m.mark.split(' ')) };
}
function netWords(t) {
  const n = net(), ws = (clean(t).match(/\p{L}+|!!+/gu) || []).filter(w => w.length < 25).map(w => w[0] === '!' ? '!!' : w); if (!ws.length) return ws;
  const c = ws.filter(w => n.mark.has(w)).length, k = ws.filter(w => n.roman.has(w)).length;
  const ur = (c >= 2 && c / ws.length >= .13) || (ws.length <= 5 && c >= 1 && k / ws.length >= .4);
  return (ur ? ws.flatMap(w => n.roman.get(w) || [w]) : ws).slice(0, 400);
}
function netRaw(t) {
  const n = net(), D = n.d, ids = netWords(t).slice(0, 120).map(w => n.map.get(w) || 1); if (!ids.length) ids.push(1);
  const L = ids.length, F = n.conv[0][0].shape[0], feat = new Float32Array(F * 5 + D), T = Math.max(L, 5); let q = 0;
  for (const [W, B] of n.conv) {
    const k = W.shape[2], wa = W.a, E = n.e;
    for (let f = 0; f < F; f++) {
      let best = 0; const off = f * D * k;
      for (let p = -(k - 1); p < T; p++) {
        let s = B.a[f];
        for (let j = 0; j < k; j++) { const i = p + j; if (i < 0 || i >= L) continue; const e = ids[i] * D, w = off + j * D; for (let d = 0; d < D; d++) s += E[e + d] * wa[w + d]; }
        if (s > best) best = s;
      }
      feat[q++] = best;
    }
  }
  for (const i of ids) for (let d = 0; d < D; d++) feat[q + d] += n.e[i * D + d] / L;
  const [H, HB] = n.h, [O, OB] = n.o, w = feat.length; let z = OB.a[0];
  for (let h = 0; h < HB.a.length; h++) { let s = HB.a[h]; for (let i = 0; i < w; i++) s += H.a[h * w + i] * feat[i]; if (s > 0) z += s * O.a[h]; }
  return z;
}
/* message score = average vote of the word model and the neural network */
function msgLogit(t) { const m = model('msg'), ws = words(t); return (m.cal[0] * (m.b + block(m, wordFeats(ws)) + block(m, charFeats(ws))) + m.cal[1] + netRaw(t)) / 2; }
const msgScore = t => sig(msgLogit(t));

/* ---------- sentences ---------- */
function sentences(t) {
  t = String(t).replace(/(?<=[a-z])\.(?=[A-Z][a-z])/g, '. '); const o = [];
  for (let s of t.split(/(?<=[.!?])\s+|\n+|\s*[•·▪●]\s*/)) {
    s = s.replace(/^[ \-*\t]+|[ \-*\t]+$/g, '');
    while (s.length > 260) { let k = s.lastIndexOf(' ', 259); if (k < 120) k = 260; o.push(s.slice(0, k)); s = s.slice(k).trim(); }
    if (!s) continue;
    const l = o.length - 1;
    if (l >= 0 && (s.length < 25 || o[l].length < 25) && o[l].length + s.length < 260) o[l] += ' ' + s; else o.push(s);
  }
  return o;
}

/* ---------- links ---------- */
const SL2 = new Set('co com net org gov edu ac gob go or ne gen web info biz mil nom k12'.split(' '));
const FREE = new Set('github.io gitlab.io pages.dev workers.dev web.app firebaseapp.com weebly.com weeblysite.com wixsite.com blogspot.com wordpress.com netlify.app vercel.app herokuapp.com r2.dev glitch.me repl.co replit.app 000webhostapp.com godaddysites.com webflow.io framer.app square.site ukit.me jimdosite.com yolasite.com webador.com mystrikingly.com duckdns.org ddns.net hopto.org lovable.app gitbook.io cloudfront.net amazonaws.com azurewebsites.net windows.net myshopify.com carrd.co site123.me tilda.ws ngrok.io ngrok-free.app onrender.com surge.sh bit.ly tinyurl.com cutt.ly t.co is.gd rb.gy shorturl.at wa.me t.me google.com microsoft.com'.split(' '));
const SHORTS = new Set('bit.ly tinyurl.com cutt.ly t.co is.gd rb.gy shorturl.at ow.ly goo.gl rebrand.ly s.id t.ly tiny.cc v.gd bl.ink shorte.st qr.ly lnkd.in'.split(' '));
const BRANDS = 'paypal apple icloud microsoft office365 outlook amazon netflix facebook instagram whatsapp telegram google gmail linkedin indeed dhl fedex usps ups chase wellsfargo bankofamerica citibank hsbc barclays santander coinbase binance metamask trustwallet steam roblox discord tiktok twitter adobe dropbox docusign ebay walmart costco spotify irs ezpass easypaisa jazzcash hbl ubl meezan nadra upwork fiverr glassdoor'.split(' ');
const JOBSITES = new Set('linkedin.com indeed.com glassdoor.com rozee.pk mustakbil.com greenhouse.io lever.co myworkdayjobs.com smartrecruiters.com workable.com ashbyhq.com icims.com bayt.com naukri.com monster.com ziprecruiter.com oraclecloud.com upwork.com fiverr.com jobstreet.com simplyhired.com wellfound.com njp.gov.pk ppsc.gop.pk fpsc.gov.pk'.split(' '));
const USERPAGES = /^(docs|forms|sites|drive|script|storage)\.google\.com$|^forms\.(gle|office\.com)$|^forms\.microsoft\.com$/;
const strip = u => u.trim().replace(/^["']+|["']+$/g, '').replace(/^[a-z]+:\/\//i, '').replace(/^www\d?\./i, '').replace(/\/+$/, '');
function regdom(u) {
  const h = u.split(/[/?#]/)[0].split('@').pop().split(':')[0].toLowerCase(), p = h.split('.');
  if (/^[\d.]+$/.test(h)) return h;
  if (p.length >= 3 && SL2.has(p[p.length - 2]) && p[p.length - 1].length === 2) return p.slice(-3).join('.');
  return p.slice(-2).join('.');
}
const bucket = (n, c) => { for (let i = 0; i < c.length; i++) if (n <= c[i]) return i; return c.length; };
const cnt = (s, r) => (s.match(r) || []).length;
function linkFeats(u) {
  u = strip(u).toLowerCase(); const mm = /^([^/?#]*)([\s\S]*)$/.exec(u); let host = mm[1]; const path = mm[2].slice(0, 200), T = [];
  const at = host.includes('@'); host = host.split('@').pop(); const port = host.includes(':'); host = host.split(':')[0];
  const reg = regdom(host), ip = /^[\d.]+$/.test(host), lab = host.split('.'), name = reg.split('.')[0], sub = host.length > reg.length ? host.slice(0, -reg.length - 1) : '';
  T.push(ip ? '#ip' : '#tld=' + lab[lab.length - 1], '#hl' + bucket(host.length, [8, 12, 16, 20, 26, 34, 45, 60]), '#pl' + bucket(path.length, [0, 8, 20, 40, 70, 120, 199]),
    '#dots' + Math.min(lab.length, 6), '#hy' + bucket(cnt(host, /-/g), [0, 1, 2, 3]), '#dg' + bucket(cnt(host, /\d/g), [0, 1, 2, 4, 7]), '#pd' + bucket(cnt(path, /\d/g), [0, 2, 6, 12, 25]),
    '#sl' + Math.min(cnt(path, /\//g), 6), '#nl' + bucket(name.length, [4, 7, 10, 14, 20]), '#vw' + Math.floor(5 * cnt(name, /[aeiou]/g) / Math.max(1, name.length)));
  if (at) T.push('#at'); if (port) T.push('#port'); if (host.includes('xn--')) T.push('#puny'); if (FREE.has(reg)) T.push('#free'); if (SHORTS.has(reg)) T.push('#short'); if (path.includes('%')) T.push('#pct');
  for (const b of BRANDS) { if (name.includes(b) && name !== b) T.push('#brandinname'); if (sub && sub.includes(b)) T.push('#brandinsub'); if (b.length > 3 && path.includes(b)) T.push('#brandinpath'); }
  const e = /\.(php|html?|exe|apk|zip)(\?|$)/.exec(path); if (e) T.push('#ext=' + e[1]);
  const h = '^' + host + '$';
  for (let n = 2; n <= 5; n++) for (let i = 0; i + n <= h.length; i++) T.push(h.slice(i, i + n));
  for (let n = 3; n <= 4; n++) for (let i = 0; i + n <= path.length; i++) T.push('/' + path.slice(i, i + n));
  return { T: [...new Set(T)], host, path, reg, ip, sub, name, at, port };
}
function linkRaw(u) {
  const m = model('url'), f = linkFeats(u); let n = 0, s = 0, k; const parts = [];
  for (const t of f.T) if ((k = m.map.get(t)) !== undefined) { n++; s += m.w[k]; parts.push([t, m.w[k]]); }
  const d = Math.sqrt(n) || 1; f.p = sig(m.b + s / d); f.parts = parts.map(([t, w]) => [t, w / d]); return f;
}
let siteSet; function known(reg) {
  if (!siteSet) siteSet = new Set(new Uint32Array(b64(M.sites)));
  let h = 2166136261; for (const c of new TextEncoder().encode(reg)) h = Math.imul(h ^ c, 16777619) >>> 0; return siteSet.has(h);
}

root.JobScanCore = { model, netWords, netRaw, msgLogit, msgScore, clean, words, wordFeats, charFeats, textScore, sentences, linkRaw, linkFeats, regdom, strip, known, USERPAGES, JOBSITES, SHORTS, FREE, BRANDS, sig };
})(typeof window !== 'undefined' ? window : globalThis);
