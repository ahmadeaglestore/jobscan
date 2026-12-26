"""Run: python -m pytest backend   (uses a pretend network, no internet needed)"""
import json, socket, pytest, app as A
PAGES = {}
class R:
    def __init__(s, st, h, b): s.status, s.headers, s.b = st, h, b
    def stream(s, n, decode_content=True): yield s.b
class Pool:
    def __init__(s, **k): s.k = k
    def request(s, m, path, headers=None, **k): st, h, b = PAGES[headers['Host'] + path]; return R(st, h, b)
    def close(s): pass
IPS = {'good.com': '93.184.216.34', 'short.ly': '93.184.216.34', 'inside.com': '10.0.0.5', 'meta.com': '169.254.169.254', 'local.com': '127.0.0.1', 'six.com': '::1', 'map.com': '::ffff:127.0.0.1', 'rdap.org': '93.184.216.34', 'mix.com': ['93.184.216.34', '192.168.1.1']}
@pytest.fixture(autouse=True)
def net(monkeypatch):
    def gai(h, p, **k):
        if h not in IPS: raise socket.gaierror
        v = IPS[h]; return [(0, 0, 0, '', (i, p)) for i in (v if isinstance(v, list) else [v])]
    monkeypatch.setattr(A.socket, 'getaddrinfo', gai); monkeypatch.setattr(A.urllib3, 'HTTPSConnectionPool', lambda **k: Pool(**k)); monkeypatch.setattr(A.urllib3, 'HTTPConnectionPool', lambda **k: Pool(**k))
    PAGES.clear(); A.cache.clear(); A.hits.clear()
c = A.app.test_client(); H = {'Content-Type': 'text/html'}
def get(u): r = c.get('/read', query_string={'url': u}); return r.status_code, r.get_json()
def test_page_text():
    PAGES['good.com/job'] = (200, H, b'<title>Clerk</title><nav>menu</nav><main><h1>Clerk</h1><p>Pay the fee first.</p></main><form><input name="card-number"></form><script>x</script>')
    s, j = get('https://good.com/job'); assert s == 200 and 'Pay the fee first.' in j['text'] and 'menu' not in j['text'] and j['asks_for'] == ['card']
def test_job_block():
    d = {'@graph': [{'@type': 'JobPosting', 'title': 'Nurse', 'hiringOrganization': {'name': 'City Hospital'}, 'description': '<p>' + 'Care for patients. ' * 20 + '</p>'}]}
    PAGES['good.com/n'] = (200, H, ('<script type="application/ld+json">%s</script><body>cookie text</body>' % json.dumps(d)).encode())
    s, j = get('good.com/n'); assert j['is_job'] and j['company'] == 'City Hospital' and j['text'].startswith('Nurse') and 'cookie' not in j['text']
@pytest.mark.parametrize('u', ['http://inside.com', 'http://meta.com/latest', 'http://local.com', 'http://six.com', 'http://map.com', 'http://mix.com', 'ftp://good.com', 'file:///etc/passwd', 'http://good.com:8080', 'http://a:b@good.com', 'http://localhost', 'http://127.0.0.1', 'http://[::1]/', 'javascript:alert(1)', '', 'http://good.com:abc'])
def test_unsafe_refused(u): s, j = get(u); assert s in (400, 404) and not j['ok']
def test_redirect_followed_and_checked():
    PAGES['short.ly/a'] = (302, {'Location': 'https://good.com/job'}, b''); PAGES['good.com/job'] = (200, H, b'<body>hello there</body>')
    s, j = get('https://short.ly/a'); assert j['url'] == 'https://good.com/job' and len(j['hops']) == 2
    PAGES['short.ly/b'] = (302, {'Location': 'http://meta.com/x'}, b''); s, j = get('https://short.ly/b'); assert s == 400
    PAGES['short.ly/c'] = (302, {'Location': '/c'}, b''); s, j = get('https://short.ly/c'); assert s == 508
def test_blocked_and_files():
    PAGES['good.com/x'] = (403, H, b''); assert get('https://good.com/x')[0] == 403
    PAGES['good.com/f'] = (200, {'Content-Type': 'application/pdf'}, b''); assert get('https://good.com/f')[0] == 415
def test_domain_age():
    PAGES['rdap.org/domain/good.com'] = (200, {}, json.dumps({'events': [{'eventAction': 'registration', 'eventDate': '2020-01-05T10:00:00.123Z'}]}).encode())
    j = c.get('/domain?name=good.com').get_json(); assert j['registered'] == '2020-01-05' and j['days'] > 2000
    assert c.get('/domain?name=../x').status_code == 400
def test_limit():
    for _ in range(A.PER_MINUTE): c.get('/read?url=')
    assert c.get('/read?url=').status_code == 429
