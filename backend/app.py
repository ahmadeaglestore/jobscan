"""
JobScan backend.
The three trained models run in the visitor's browser. This small server only does what a browser is
not allowed to do: open the page behind a job link and return its text, and look up how old a domain is.

GET /health              -> {"ok": true}
GET /read?url=...        -> title, text and final address of a public web page
GET /domain?name=...     -> date on which a domain was registered (public RDAP data)
"""
import ipaddress, json, os, re, socket, time
from collections import OrderedDict, defaultdict, deque
from datetime import datetime, timezone
from threading import Lock
from urllib.parse import urljoin, urlsplit

import urllib3
from bs4 import BeautifulSoup
from flask import Flask, jsonify, request

app = Flask(__name__)
ALLOWED = [o.strip().rstrip('/') for o in os.environ.get('ALLOWED_ORIGINS', '*').split(',') if o.strip()]
MAX_BYTES, MAX_HOPS, TIMEOUT, MAX_TEXT = 2_000_000, 5, urllib3.Timeout(connect=5, read=10), 30_000
PER_MINUTE = int(os.environ.get('REQUESTS_PER_MINUTE', '30'))
AGENT = 'Mozilla/5.0 (compatible; JobScan/1.0; student project)'


class Refused(Exception):
    """A problem we can explain to the visitor."""
    def __init__(self, message, code=400): super().__init__(message); self.code = code


# ---------- safety: only public web addresses ----------
def public_ip(host, port):
    """Returns one public IP of the host. Refuses if ANY address is private, so the server cannot be used to reach inside networks."""
    try: found = {i[4][0] for i in socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)}
    except (socket.gaierror, UnicodeError): raise Refused('This website does not exist or is offline.', 404)
    for ip in found:
        a = ipaddress.ip_address(ip.split('%')[0]); a = getattr(a, 'ipv4_mapped', None) or a
        if not a.is_global or a.is_multicast: raise Refused('This address is not a public website.')
    return sorted(found, key=lambda x: ':' in x)[0]


def parse(url):
    url = url.strip()
    if not re.match(r'^[a-z][a-z0-9+.-]*://', url, re.I): url = 'https://' + url
    try: p = urlsplit(url); port = p.port
    except ValueError: raise Refused('This is not a valid link.')
    if p.scheme.lower() not in ('http', 'https'): raise Refused('Only http and https links can be checked.')
    if not p.hostname or '.' not in p.hostname or len(url) > 2000: raise Refused('This is not a valid link.')
    if p.username or p.password: raise Refused('Links with a user name inside are not opened.')
    if port not in (None, 80, 443): raise Refused('Only normal web ports are allowed.')
    return url, p, port or (443 if p.scheme.lower() == 'https' else 80)


def fetch_once(url):
    """One request. It connects to the exact IP that was checked, so the name cannot change in between."""
    url, p, port = parse(url)
    host = p.hostname.encode('idna').decode() if not p.hostname.isascii() else p.hostname
    ip = public_ip(host, port); kw = dict(host=ip, port=port, timeout=TIMEOUT, retries=False, maxsize=1)
    pool = (urllib3.HTTPSConnectionPool(server_hostname=host, assert_hostname=host, **kw) if p.scheme.lower() == 'https'
            else urllib3.HTTPConnectionPool(**kw))
    path = (p.path or '/') + ('?' + p.query if p.query else '')
    try:
        r = pool.request('GET', path, redirect=False, preload_content=False,
                         headers={'Host': host, 'User-Agent': AGENT, 'Accept': 'text/html,text/plain;q=0.8', 'Accept-Language': 'en', 'Accept-Encoding': 'gzip'})
        body, start = b'', time.time()
        if r.status not in (301, 302, 303, 307, 308):
            for part in r.stream(65536, decode_content=True):
                body += part
                if len(body) >= MAX_BYTES or time.time() - start > 15: break
        return url, r.status, r.headers, body[:MAX_BYTES]
    except urllib3.exceptions.SSLError: raise Refused('The website has a broken security certificate.', 502)
    except urllib3.exceptions.HTTPError: raise Refused('The website did not answer.', 504)
    finally: pool.close()


# ---------- page -> text ----------
def job_from_data(soup):
    """Many job sites describe the job in a hidden JobPosting block. It is cleaner than the visible page."""
    for tag in soup.find_all('script', type='application/ld+json'):
        try: data = json.loads(tag.string or '')
        except ValueError: continue
        stack = [data]
        while stack:
            x = stack.pop()
            if isinstance(x, list): stack += x
            elif isinstance(x, dict):
                kind = x.get('@type'); kind = kind if isinstance(kind, list) else [kind]
                if 'JobPosting' in kind:
                    org = x.get('hiringOrganization'); org = org.get('name', '') if isinstance(org, dict) else org or ''
                    desc = BeautifulSoup(BeautifulSoup(str(x.get('description', '')), 'html.parser').get_text('\n'), 'html.parser').get_text('\n')
                    return {'title': str(x.get('title', '')), 'company': str(org), 'text': desc}
                stack += [v for v in x.values() if isinstance(v, (dict, list))]
    return None


def tidy(t): return re.sub(r'\n{3,}', '\n\n', re.sub(r'[ \t\xa0]+', ' ', re.sub(r' *\n *', '\n', t))).strip()


def read_page(url):
    hops = []
    for _ in range(MAX_HOPS + 1):
        url, status, head, body = fetch_once(url); hops.append(url)
        if status in (301, 302, 303, 307, 308) and head.get('Location'): url = urljoin(url, head['Location']); continue
        break
    else: raise Refused('This link jumps between too many pages.', 508)
    if status in (401, 403, 429, 999): raise Refused('This website does not let other programs read its pages. Copy the text and paste it instead.', 403)
    if status >= 400: raise Refused('The page was not found (error %d).' % status, 404)
    kind = (head.get('Content-Type') or '').lower()
    if kind and not any(k in kind for k in ('html', 'text/plain', 'xml')): raise Refused('This link opens a file, not a page.', 415)
    soup = BeautifulSoup(body, 'html.parser'); job = job_from_data(soup)
    title = tidy(soup.title.get_text()) if soup.title else ''
    asks = sorted({w for f in soup.find_all('input') for w in ('password', 'card', 'cvv', 'otp', 'pin')
                   if re.search(r'\b%s\b' % w, ' '.join(str(f.get(k, '')) for k in ('type', 'name', 'id', 'placeholder', 'autocomplete')).lower().replace('-', ' ').replace('_', ' '))})
    for t in soup(['script', 'style', 'noscript', 'svg', 'nav', 'footer', 'header', 'form', 'template', 'iframe']): t.decompose()
    main = soup.find('main') or soup.find('article') or soup.body or soup
    text = tidy(main.get_text('\n'))
    if job and len(job['text']) > 150: text = tidy('\n'.join(x for x in (job['title'], job['company'], job['text']) if x))
    return {'ok': True, 'url': url, 'hops': hops, 'title': title[:300], 'company': (job or {}).get('company', '')[:200], 'is_job': bool(job),
            'text': text[:MAX_TEXT], 'asks_for': asks}


# ---------- domain age ----------
def domain_age(name):
    name = name.strip().lower().rstrip('.')
    if not re.fullmatch(r'(?=.{4,253}$)([a-z0-9-]{1,63}\.)+[a-z]{2,63}', name): raise Refused('This is not a valid domain.')
    url = 'https://rdap.org/domain/' + name
    for _ in range(4):
        url, status, head, body = fetch_once(url)
        if status in (301, 302, 303, 307, 308) and head.get('Location'): url = urljoin(url, head['Location']); continue
        break
    if status != 200: raise Refused('No public record was found for this domain.', 404)
    try: events = json.loads(body).get('events', [])
    except ValueError: raise Refused('No public record was found for this domain.', 404)
    for e in events:
        if e.get('eventAction') == 'registration':
            d = datetime.fromisoformat(re.sub(r'\.\d+', '', e['eventDate']).replace('Z', '+00:00'))
            if d.tzinfo is None: d = d.replace(tzinfo=timezone.utc)
            return {'ok': True, 'domain': name, 'registered': d.date().isoformat(), 'days': (datetime.now(timezone.utc) - d).days}
    raise Refused('The registration date of this domain is hidden.', 404)


# ---------- web layer: small cache, limit per visitor, CORS ----------
cache, hits, lock = OrderedDict(), defaultdict(deque), Lock()


def cached(key, make, seconds):
    with lock:
        if key in cache and cache[key][0] > time.time(): return cache[key][1]
    value = make()
    with lock:
        cache[key] = (time.time() + seconds, value)
        while len(cache) > 300: cache.popitem(last=False)
    return value


@app.before_request
def limit():
    if request.path in ('/', '/health') or request.method == 'OPTIONS': return
    who = (request.headers.get('X-Forwarded-For') or request.remote_addr or '?').split(',')[0].strip(); now = time.time()
    with lock:
        q = hits[who]
        while q and q[0] < now - 60: q.popleft()
        if len(q) >= PER_MINUTE: return jsonify(ok=False, error='Too many checks. Wait one minute.'), 429
        q.append(now)
        if len(hits) > 5000: hits.clear()


@app.after_request
def cors(r):
    o = request.headers.get('Origin', '')
    if '*' in ALLOWED: r.headers['Access-Control-Allow-Origin'] = '*'
    elif o in ALLOWED: r.headers['Access-Control-Allow-Origin'] = o; r.headers['Vary'] = 'Origin'
    r.headers['X-Content-Type-Options'] = 'nosniff'
    return r


@app.errorhandler(Refused)
def refused(e): return jsonify(ok=False, error=str(e)), e.code


@app.errorhandler(Exception)
def broken(e):
    if hasattr(e, 'code') and isinstance(e.code, int): return jsonify(ok=False, error='Not found.' if e.code == 404 else 'Bad request.'), e.code
    app.logger.exception('unexpected'); return jsonify(ok=False, error='The page could not be read.'), 500


@app.get('/')
@app.get('/health')
def health(): return jsonify(ok=True, name='JobScan backend')


@app.get('/read')
def read():
    u = request.args.get('url', '')
    if not u.strip(): raise Refused('Send a link: /read?url=https://...')
    return jsonify(cached('r ' + u, lambda: read_page(u), 600))


@app.get('/domain')
def domain():
    n = request.args.get('name', ''); return jsonify(cached('d ' + n, lambda: domain_age(n), 86400))


if __name__ == '__main__': app.run(port=int(os.environ.get('PORT', 5000)))
