import pandas as pd,re,glob,csv,random
from own_messages import SCAM,REAL
from own_jobs import RED,SAFE,SCAM_AD,REAL_AD
from slots import fill,noise
R='/home/claude/js/raw/'
def key(t): return re.sub(r'\W+',' ',re.sub(r'\d+|x{2,}|https?\S+','',str(t).lower())).strip()[:45]
def load(copies=24,seed=3):
    r=random.Random(seed);rows=[]   # text,label,source,group
    add=lambda t,y,s,g:rows.append((t,y,s,g))
    for nm,Ls,y in[('own',SCAM,1),('own',REAL,0),('own_line',RED,1),('own_line',SAFE,0),('own_ad',SCAM_AD,1),('own_ad',REAL_AD,0)]:
        for i,t in enumerate(Ls):
            for _ in range(copies if nm=='own' else copies//2): add(noise(fill(t,r),r),y,nm,f'{nm}{y}_{i}')
    seen=set()
    def uniq(t,y,s,n=None):
        k=key(t)
        if len(k)<8 or k in seen: return
        seen.add(k);add(str(t),y,s,k[:18])
    u=pd.read_csv(R+'justmarkham_pycon-2016-tutorial/data/sms.tsv',sep='\t',header=None)
    for l,t in zip(u[0],u[1]): uniq(t,int(l=='spam'),'uci')
    for f in sorted(glob.glob(R+'AbayomiAlli_SMS-Spam-Dataset/ExAIS*/*.csv')):
        for q in csv.reader(open(f,errors='ignore')):
            if len(q)>7 and q[6].strip().upper()=='HAM': uniq(', '.join(x for x in q[7:] if x),0,'exais')
    j=re.compile(r'\b(?:part-?time|full-?time|recruit|hiring|hire|jobs?|vacanc\w*|work from home|online work|daily (?:salary|income)|per day|a day)\b',re.I); neg=re.compile(r'loan|credit card|cashback|recharge|vote|parking|doctor|survey',re.I)
    en=re.compile(r'\b(?:the|you|your|be|to|for|we)\b',re.I)
    for f in sorted(glob.glob(R+'sh/x/*.txt')):
        for t in open(f,errors='ignore').read().split('\n'):
            if j.search(t) and not neg.search(t) and re.search(r'whats?\s*app|wa\s?\.\s?me|telegram|earn|salary|daily|per day',t,re.I): uniq(t,1,'real_jobscam')
    h=pd.read_csv(R+'sh/train/tweet_spam_labeelled.csv')
    for t,l,c in zip(h.iloc[:,0],h.iloc[:,1],h.iloc[:,2]):
        if l=='en' and c=='Fraud': uniq(t,1,'tweet_fraud')
    w=pd.read_csv(R+'wspr-ncsu_sms-phishing/phishing_messages.csv',names=list('abcdefg'),skiprows=1,low_memory=False).d.astype(str)
    w=w.sample(frac=1,random_state=1);n=0
    for t in w:
        if len(re.findall(en,t))>=2 and 40<len(t)<600:
            m=len(rows);uniq(t,1,'gateway_phish');n+=len(rows)>m
            if n>=2500: break
    s=pd.read_csv(R+'Smat26_Roman-Urdu-Dataset/Dataset/Roman Urdu DataSet.csv',header=None,on_bad_lines='skip').sample(frac=1,random_state=2);n=0
    for t in s[0].astype(str):
        if 20<len(t)<350:
            m=len(rows);uniq(t,0,'roman_urdu');n+=len(rows)>m
            if n>=5000: break
    return pd.DataFrame(rows,columns=['text','y','src','g'])
