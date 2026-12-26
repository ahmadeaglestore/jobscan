/* JobScan decisions: joins the model scores into one result and explains it. */
(function (root) {
'use strict';
const C = root.JobScanCore;

/* Red-flag list. These are plain rules, shown next to the model score as a second opinion.
   They never change the score. */
const FLAGS = [
  ['fee', 'Asks you to pay first', 'Real employers never charge you for a job, a form, a visa or training.',
    /\b(?:pay|send|deposit|transfer|submit|remit|bhej\w*|jama|dene|dein|de do|do aur|karwa\w*|lagenge|lagte|advance|token|recharge|top up)\b.{0,60}(?:\b(?:rs|pkr|inr|usd|aed|rupees?|rupay|dollars?|pounds?|euros?|hazar|lakh|k)\b|[$£€₹]|\b(?:fee|fees|charges?|dues|amount|advance|deposit|security|tax)\b)|\d[\d,.]*\s*(?:ki |ka |ke )?(?:fees?|advance|security)\b|\b(?:registration|joining|processing|security|visa|medical|training|form|file|activation|courier|enrolment|service)\s*(?:fee|fees|charges?|deposit)\b|(?:[$£€₹]\s?\d|\b(?:rs|pkr)\.?\s?\d|\d\s?(?:rupay|rupees|hazar|lakh)).{0,40}\b(?:bhej\w*|jama|advance|pehle|deposit|fee|fees)\b/i],
  ['chat', 'Moves you to WhatsApp or Telegram', 'Scammers use chat apps because they are hard to trace. Ask for an official email or an office visit.',
    /\b(?:telegram|signal|hangouts|google chat|t\.me|wa\.me)\b|\b(?:contact|message|msg|add|text|write|reach|rabta|join)\b.{0,30}whats?\s?app|whats?\s?app.{0,25}\b(?:only|now|par|to (?:start|accept|apply))\b/i],
  ['secret', 'Asks for private details', 'Never share a PIN, OTP, password, card number or bank login with anyone.',
    /\b(?:otp|pin code|atm pin|\bpin\b|cvv|password|verification code|digit code|one time|bank login|online banking|social security|ssn|routing number)\b|\b(?:bank|card) (?:details|information|number)\b|\b(?:code|cnic|card).{0,25}\b(?:bhej\w*|bata\w*|share|send|photo|scan|copy)\b/i],
  ['money', 'Uses your bank account for other people\'s money', 'This is money laundering. You can lose your account and face a police case.',
    /\b(?:cheque|check|money order)\b.{0,90}\b(?:deposit|cash|vendor|supplier|purchase|buy|forward|gift)\b|\b(?:keep|take).{0,20}(?:percent|%|share).{0,60}|\b(?:forward|wire|transfer) the (?:rest|balance|remaining|remainder)|western union|gift cards?|\b\d+\s?(?:%|percent)\b.{0,40}\b(?:rakh|keep|yours|wage|share)\b/i],
  ['pay', 'Promises very easy money', 'High daily pay for simple phone tasks is the most common online job scam.',
    /\b(?:earn|make|kama\w*|income|salary|get paid|receive|milega|milenge)\b.{0,45}(?:\b(?:daily|per day|a day|every day|each day|rozana|an hour|per hour|hafta|evening)\b)|\b(?:rozana|daily)\b.{0,25}(?:kama\w*|earn|income|payout|\d)|\b(?:like|follow|rate|review)\w*\b.{0,40}\b(?:earn|paid|pays?|get|make)\b|double your|guaranteed (?:profit|income)|\b(?:invest|lagao)\b/i],
  ['noint', 'No interview and no experience', 'A company that hires without speaking to you is not checking you. It wants something else.',
    /\bno (?:interview|test|experience|documents|degree|skills?)\b.{0,40}\bno\b|without (?:any )?(?:test|interview)|no (?:phone )?interview|bina (?:test|interview|parhai|tajurba)|interview (?:nahi|by text|by chat)|direct joining|hired immediately|start (?:today|immediately)/i],
  ['rush', 'Puts you under time pressure', 'Pressure stops you from checking. Take a day; a real job will still be there.',
    /\b(?:hurry|urgent(?:ly)?|last chance|only (?:few|today|the first)|seats? (?:are )?(?:limited|filling|full|kam|thori)|limited (?:seats|slots|spots)|within \d+ hours|before (?:5|midnight|tonight)|jaldi|foran|aaj hi|aakhri din|expires?|final notice)\b/i],
  ['secrecy', 'Asks you to keep it secret or use a contact', 'Buying a post through an insider is a crime and almost always a fraud.',
    /\b(?:keep (?:this|it) (?:secret|confidential)|do not tell|don't tell|kisi ko (?:mat |na )?bata\w*|setting hai|safarish|jaan pehchan|through (?:my |a )?(?:contact|source|reference)|quota)\b/i],
  ['free', 'Uses a free email address', 'A real company writes from its own domain, not from Gmail or Yahoo.', /@(?:gmail|yahoo|hotmail|outlook|live|aol|ymail)\./i],
  ['id', 'Wants your ID or passport too early', 'Share documents only at the office or after a signed contract.',
    /\b(?:passport|licen[cs]e|id card|cnic|shanakhti)\b.{0,40}\b(?:scan|photo|picture|copy|bhej\w*|front|both sides)\b|\b(?:photo|picture|copy|scan) of (?:your |both )?.{0,20}(?:passport|licen[cs]e|id|card)\b/i]
];
const NEG = /\b(?:never|not|don'?t|do not|does not|doesn'?t|without any fee|no fee|free of|beware|nahi leti|nahi leta|koi fees nahi|muft|hoshiyar|na (?:batayen|bhejen|dein|den|karen)|mat (?:batana|dena))\b/i;
const FAKEFREE = /(?:refundable|wapas)/i;

const URLRX = /(?:https?:\/\/|www\.)[^\s<>"')]+|\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|xyz|top|online|site|info|click|shop|live|store|website|space|icu|club|vip|biz|app|io|co|ly|gd|gl|pk|uk|ru|cn|cc|work|link|me)(?:\/[^\s<>"')]*)?(?![\w@])/gi;
const isLink = t => { t = t.trim(); return !/\s/.test(t) && t.length > 3 && (/^https?:\/\//i.test(t) || /^[\w-]+(\.[\w-]+)+([/?#:].*)?$/.test(t)) && !/@/.test(t.split('/')[0]); };
function findLinks(t) {
  const o = []; for (const m of t.matchAll(URLRX)) { const i = m.index; if (t[i - 1] === '@' || t[i - 1] === '.') continue; let u = m[0].replace(/[.,;:!?]+$/, ''); if (!/^https?:|^www\./i.test(u) && !/\//.test(u) && u.split('.').pop() === 'me') continue; if (!o.includes(u)) o.push(u); }
  return o.slice(0, 8);
}
const band = p => p >= .65 ? 'scam' : p >= .35 ? 'unsure' : 'ok';

function detect(t) {
  t = t.trim(); if (!t) return ''; if (isLink(t)) return 'link';
  return (t.length > 600 || t.split(/\s+/).length > 95) ? 'job' : 'message';
}

/* remove one word at a time and see how much the score moves */
function wordImpact(text, limit) {
  const parts = text.split(/(\s+)/), idx = parts.map((p, i) => /\S/.test(p) ? i : -1).filter(i => i >= 0);
  const base = C.msgLogit(text), out = parts.map(t => ({ t, d: 0 }));
  if (idx.length > (limit || 130)) return out;
  for (const i of idx) { const c = parts.slice(); c[i] = ''; out[i].d = base - C.msgLogit(c.join('')); }
  return out;
}

function checkText(text, opts) {
  opts = opts || {}; text = String(text).slice(0, 30000);
  const nw = C.words(text).length, S = C.sentences(text).slice(0, 400).map(t => ({ t, p: C.msgScore(t) }));
  const whole = C.msgScore(text), long = nw >= 40, doc = long ? C.textScore('job', text) : null;
  const top = S.reduce((a, b) => b.p > a.p && (nw < 12 || C.words(b.t).filter(w => w[0] !== 'x').length > 4) ? b : a, { p: 0, t: '' });
  let p = Math.max(whole, Math.pow(top.p, 1.8), doc || 0);
  const links = opts.skipLinks ? [] : findLinks(text).map(checkLink), badLink = links.filter(l => !l.known && !l.chat).reduce((a, l) => Math.max(a, l.p), 0);
  if (long ? (badLink > .9 && p > .15) : badLink > .65) p = Math.max(p, badLink * .9);
  const flags = [];
  for (const [id, title, why, rx] of FLAGS) {
    for (const s of S) {
      const m = rx.exec(s.t); if (!m) continue;
      if (NEG.test(s.t) && s.p < .6) continue; if (s.p < .3 && p < .5) continue;
      if (id === 'free' ? p < .35 : false) continue;
      flags.push({ id, title, why, quote: s.t }); break;
    }
  }
  const latin = (text.match(/[a-z]/gi) || []).length, letters = (text.match(/\p{L}/gu) || []).length;
  const parts = [{ name: 'Wording of the whole text', p: whole }, { name: 'Most suspicious sentence', p: top.p, quote: top.t }];
  if (long) parts.unshift({ name: 'Style of the whole advert', p: doc });
  if (links.length) parts.push({ name: 'Links inside the text', p: Math.max(...links.map(l => l.p)) });
  return { kind: long && (opts.kind !== 'message') ? 'job' : 'message', p, band: band(p), parts, sentences: S, flags, links, words: nw, text,
    tooShort: nw < 4, language: letters > 20 && latin / letters < .5 };
}

const hasBrand = r => C.BRANDS.find(b => b.length > 2 && ((r.name.split('-').includes(b) || (b.length > 4 && r.name.includes(b))) && r.name !== b || (r.sub && r.sub.split(/[.-]/).includes(b))));
function checkLink(url) {
  const r = C.linkRaw(url), u = C.strip(url), full = url.trim(), userPage = C.USERPAGES.test(r.host), chat = r.reg === 'wa.me' || r.reg === 't.me', short = C.SHORTS.has(r.reg);
  const known = !userPage && !chat && !short && C.known(r.reg), jobsite = C.JOBSITES.has(r.reg), raw = r.p, checks = [];
  let p = raw; if (known) p = Math.min(p, .08); else if (userPage || chat || short) p = .5;                 // the address alone cannot tell
  else if (C.FREE.has(r.reg) && !hasBrand(r) && !/log-?in|verify|secure|account|update|wallet|bank|claim|bonus|gift/.test(r.host)) p = Math.min(p, .6); // free builders host good and bad pages
  const add = (ok, t, why) => checks.push({ ok, t, why });
  if (jobsite && known) add(true, r.reg + ' is a known job site', 'Anyone can post there, so read the advert as well.');
  else if (known) add(true, r.reg + ' is a well-known website', 'It is among the 50,000 most visited sites.');
  else if (userPage) add(false, 'This page was made by a user, not by Google or Microsoft', 'Anyone can create a form or page here for free.');
  else if (chat) add(false, 'This link opens a private chat', 'It tells you nothing about who is behind it.');
  else if (short) add(false, 'Short link: the real address is hidden', 'Open it only if you know who sent it.');
  else add(null, r.reg + ' is not a widely known website', 'Small companies are normal, so this alone is not proof.');
  if (/^http:\/\//i.test(full)) add(false, 'The address starts with http, not https', 'What you type there is not protected.');
  else if (/^https:/i.test(full)) add(true, 'The connection is protected (https)', 'Scam pages use https too, so this is a small plus only.');
  if (r.ip) add(false, 'The address is only numbers', 'Real companies use a name.');
  if (r.at) add(false, 'There is an @ inside the address', 'This trick hides where the link really goes.');
  if (/xn--/.test(r.host)) add(false, 'The name uses look-alike letters', 'It may copy a real brand.');
  if (!known) {
    const b = hasBrand(r);
    if (b) add(false, 'Uses the name "' + b + '" but is not the official site', 'Type the official address yourself instead.');
    if ((r.host.match(/-/g) || []).length >= 2) add(false, 'Many hyphens in the name', 'Common in fake sites.');
    if (/\.(xyz|top|click|online|site|icu|vip|club|live|shop|space|website|buzz|cyou|sbs|cfd|bond|work|link)$/.test(r.host)) add(false, 'Ends in .' + r.host.split('.').pop() + ', a cheap ending', 'Popular with throw-away websites.');
    if (r.host.split('.').length > 4) add(false, 'Too many parts in the address', 'Only the last two parts show the real owner.');
    if (C.FREE.has(r.reg) && !userPage && !chat && !short) add(false, 'Hosted on a free website builder', 'A real employer normally has its own domain.');
  }
  /* strength of each character of the address */
  const h = r.host, A = new Array(h.length).fill(0);
  for (const [t, w] of r.parts) if (t[0] !== '#' && t[0] !== '/') { const s = '^' + h + '$'; let i = s.indexOf(t); while (i >= 0) { for (let k = 0; k < t.length; k++) { const j = i + k - 1; if (j >= 0 && j < h.length) A[j] += w / t.length; } i = s.indexOf(t, i + 1); } }
  return { kind: 'link', url: full, host: r.host, reg: r.reg, path: r.path, p, raw, band: band(p), known, jobsite, chat, short, userPage, checks, chars: [...h].map((c, i) => ({ t: c, d: A[i] })) };
}
root.JobScan = { checkText, checkLink, detect, isLink, findLinks, wordImpact, band, FLAGS };
})(typeof window !== 'undefined' ? window : globalThis);
