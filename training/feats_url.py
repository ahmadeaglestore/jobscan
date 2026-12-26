"""Turns a link into features. The SAME steps are repeated in jobscan/js/engine.js."""
import re,math
from url_data import strip,regdom,FREE
BRANDS='paypal apple icloud microsoft office365 outlook amazon netflix facebook instagram whatsapp telegram google gmail linkedin indeed dhl fedex usps ups chase wellsfargo bankofamerica citibank hsbc barclays santander coinbase binance metamask trustwallet steam roblox discord tiktok twitter adobe dropbox docusign ebay walmart costco spotify irs ezpass easypaisa jazzcash hbl ubl meezan nadra upwork fiverr glassdoor'.split()
SHORT=set('bit.ly tinyurl.com cutt.ly t.co is.gd rb.gy shorturl.at ow.ly goo.gl rebrand.ly s.id t.ly tiny.cc v.gd bl.ink shorte.st qr.ly lnkd.in'.split())
def bucket(n,cuts):
    for i,c in enumerate(cuts):
        if n<=c: return i
    return len(cuts)
def parts(u):
    u=strip(u).lower()
    m=re.match(r'^([^/?#]*)(.*)$',u,re.S)
    host=m.group(1); at='@' in host
    host=host.split('@')[-1]; port=':' in host
    return host.split(':')[0],m.group(2)[:200],at,port
def tokens(u):
    host,path,at,port=parts(u); reg=regdom(host); T=[]
    ip=bool(re.fullmatch(r'[\d.]+',host)); lab=host.split('.')
    name=reg.split('.')[0]; sub=host[:-len(reg)-1] if len(host)>len(reg) else ''
    T.append('#tld='+lab[-1] if not ip else '#ip')
    T.append('#hl%d'%bucket(len(host),[8,12,16,20,26,34,45,60])); T.append('#pl%d'%bucket(len(path),[0,8,20,40,70,120,199]))
    T.append('#dots%d'%min(len(lab),6)); T.append('#hy%d'%bucket(host.count('-'),[0,1,2,3]))
    T.append('#dg%d'%bucket(sum(c.isdigit() for c in host),[0,1,2,4,7])); T.append('#pd%d'%bucket(sum(c.isdigit() for c in path),[0,2,6,12,25]))
    T.append('#sl%d'%min(path.count('/'),6)); T.append('#nl%d'%bucket(len(name),[4,7,10,14,20]))
    v=sum(c in 'aeiou' for c in name); T.append('#vw%d'%int(5*v/max(1,len(name)))) 
    if at: T.append('#at')
    if port: T.append('#port')
    if 'xn--' in host: T.append('#puny')
    if reg in FREE: T.append('#free')
    if reg in SHORT: T.append('#short')
    if '%' in path: T.append('#pct')
    for b in BRANDS:
        if b in name and name!=b: T.append('#brandinname')
        if sub and b in sub: T.append('#brandinsub')
        if b in path and len(b)>3: T.append('#brandinpath')
    if re.search(r'\.(php|html?|exe|apk|zip)(\?|$)',path): T.append('#ext='+re.search(r'\.(php|html?|exe|apk|zip)(\?|$)',path).group(1))
    h='^'+host+'$'
    for n in (2,3,4,5):
        for i in range(len(h)-n+1): T.append(h[i:i+n])
    p=path
    for n in (3,4):
        for i in range(len(p)-n+1): T.append('/'+p[i:i+n])
    return list(dict.fromkeys(T))
