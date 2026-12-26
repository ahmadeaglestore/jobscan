"""Builds the labelled link list. 1 = phishing/scam link, 0 = normal link."""
import json,gzip,random,re,glob,csv
from urllib.parse import urlparse
R='/home/claude/js/raw/'
random.seed(7)
def strip(u):
    u=u.strip().strip('"\'')
    u=re.sub(r'^[a-z]+://','',u,flags=re.I); u=re.sub(r'^www\d?\.','',u,flags=re.I)
    return u.rstrip('/')
SL2={'co','com','net','org','gov','edu','ac','gob','go','or','ne','gen','web','info','biz','mil','nom','k12'}
def regdom(u):
    h=re.split(r'[/?#]',u)[0].split('@')[-1].split(':')[0].lower(); p=h.split('.')
    if re.fullmatch(r'[\d.]+',h): return h
    if len(p)>=3 and p[-2] in SL2 and len(p[-1])==2: return '.'.join(p[-3:])
    return '.'.join(p[-2:])
FREE=set('''github.io gitlab.io pages.dev workers.dev web.app firebaseapp.com weebly.com weeblysite.com wixsite.com blogspot.com wordpress.com netlify.app vercel.app herokuapp.com r2.dev glitch.me repl.co replit.app 000webhostapp.com godaddysites.com webflow.io framer.app square.site ukit.me jimdosite.com yolasite.com webador.com mystrikingly.com duckdns.org ddns.net hopto.org lovable.app gitbook.io cloudfront.net amazonaws.com azurewebsites.net windows.net myshopify.com carrd.co site123.me tilda.ws ngrok.io ngrok-free.app onrender.com surge.sh bit.ly tinyurl.com cutt.ly t.co is.gd rb.gy shorturl.at wa.me t.me google.com microsoft.com'''.split())
def group(u):
    d=regdom(u)
    return '.'.join(re.split(r'[/?#]',u)[0].lower().split('.')[-3:]) if d in FREE else d
def lines(f): return [strip(x) for x in open(f,errors='ignore') if x.strip()]
def load():
    P=lines(R+'Mitchellkrogza_Phishing.Database/phishing-links-ACTIVE/phishing-links-ACTIVE1.txt')+lines(R+'Mitchellkrogza_Phishing.Database/phishing-links-INACTIVE/phishing-links-INACTIVE1.txt')
    D=sum([lines(f) for f in glob.glob(R+'Mitchellkrogza_Phishing.Database/phishing-domains-ACTIVE/*[12].txt')],[])
    P2=[strip(x) for x in json.load(open(R+'ebubekirbbr_pdd/input/data_phishing_37175.json'))]
    G=[]; pop={}
    for r in csv.reader(gzip.open(R+'crux/data/global/current.csv.gz','rt')):
        if r[1].isdigit(): G.append(strip(r[0])); pop[strip(r[0])]=int(r[1])
    J=[]
    for f in ['SimplifyJobs_New-Grad-Positions','SimplifyJobs_Summer2026-Internships']: J+=[strip(x['url']) for x in json.load(open(R+f+'/.github/scripts/listings.json'))]
    O=[strip(x) for x in json.load(open(R+'ebubekirbbr_pdd/input/data_legitimate_36400.json'))]
    F=[strip(r[0]) for r in csv.reader(open(R+'faizann24_Using-machine-learning-to-detect-malicious-URLs/data/data.csv',errors='ignore')) if len(r)>1 and r[1]=='good']
    return dict(phish_links=P,phish_domains=D,phish_old=P2,crux=G,jobs=J,legit_old=O,legit_paths=F),pop
