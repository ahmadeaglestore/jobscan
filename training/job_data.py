import pandas as pd,re,random,numpy as np
from own_messages import SCAM,REAL
from own_jobs import RED,SAFE,SCAM_AD,REAL_AD
from slots import fill,noise
R='/home/claude/js/raw/'
key=lambda t:re.sub(r'\W+',' ',re.sub(r'\d+|#\w+#','',str(t).lower())).strip()
def emscad():
    d=pd.read_csv('/home/claude/fj/abbylmm_fake_job_posting/data/fake_job_postings.csv').fillna('')
    d['text']=(d.title+'. '+d.location+'. '+d.company_profile+' \n'+d.description+' \n'+d.requirements+' \n'+d.benefits)
    d['g']=np.where(d.company_profile.str.len()>30,'c'+d.company_profile.map(lambda t:key(t)[:80]),'d'+d.description.map(lambda t:key(t)[:80]))
    # adverts that share a description must also stay together
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: x=par[x]
        return x
    for g,t in zip(d.g,d.description.map(lambda t:'D'+key(t)[:80])): par[f(g)]=f(t)
    d['g']=d.g.map(f);d['k']=d.text.map(key);d=d.drop_duplicates('k')
    return pd.DataFrame(dict(text=d.text,y=d.fraudulent,src='emscad',g=d.g))
def modern():
    o=[]
    for f in['DataAnalyst','BusinessAnalyst','DataEngineer','DataScientist']:
        x=pd.read_csv(R+f'picklesueat_data_jobs_data/data/{f}.csv').fillna('')
        o.append(pd.DataFrame(dict(text=x['Job Title']+'. '+x['Location']+'. '+x['Job Description'],y=0,src='glassdoor2020',g='g'+x['Company Name'].astype(str).str.split('\n').str[0])))
    g=pd.concat(o);g['k']=g.text.map(lambda t:key(t)[:200]);g=g.drop_duplicates('k').drop(columns='k')
    x=pd.read_csv(R+'luminati-io_Indeed-dataset-samples/indeed-job-listings-information.csv').fillna('');x=x[(x.country=='US')&(x.description_text.str.len()>200)]
    i=pd.DataFrame(dict(text=x.job_title+'. '+x.location+'. '+x.description_text,y=0,src='indeed2024',g='i'+x.company_name));i['k']=i.text.map(lambda t:key(t)[:200])
    return g,i.drop_duplicates('k').drop(columns='k')
def own(r,copies=14):
    rows=[]
    for nm,Ls,y in[('own_ad',SCAM_AD,1),('own_ad',REAL_AD,0),('own_msg',SCAM,1),('own_msg',REAL,0)]:
        for i,t in enumerate(Ls):
            for _ in range(copies if nm=='own_ad' else 4): rows.append((noise(fill(t,r),r),y,nm,f'{nm}{y}_{i}'))
    return pd.DataFrame(rows,columns=['text','y','src','g'])
def inject(base,lines,y,src,r,n,k=(1,2)):
    """put 1-2 red (or safe) lines into real adverts; group = the red line, so test lines are never seen in training"""
    B=base[base.y==0].sample(n,random_state=r.randrange(10**6),replace=False);rows=[]
    for t,g in zip(B.text,B.g):
        i=r.randrange(len(lines));L=[lines[i]]
        s=re.split(r'(?<=[.!?])\s+',t);
        if r.random()<.55: s=s[:r.randint(3,9)]
        for l in L: s.insert(r.choice([len(s),len(s),r.randint(0,len(s))]),noise(fill(l,r),r) if r.random()<.3 else fill(l,r))
        rows.append((' '.join(s),y,src,g,f'{src}_{lines.index(L[0])}'))
    return pd.DataFrame(rows,columns=['text','y','src','g','line'])
def short(base,r,n):
    """only the first sentences of an advert, as people often paste a part"""
    B=base.sample(n,random_state=r.randrange(10**6));
    return pd.DataFrame(dict(text=[' '.join(re.split(r'(?<=[.!?])\s+',t)[:r.randint(3,9)]) for t in B.text],y=B.y.values,src=B.src.values+'_short',g=B.g.values))
