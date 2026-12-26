"""Message / sentence model: trains, mines hard examples, calibrates, and saves."""
import pandas as pd,numpy as np,random,pickle,time
from pools import make
from grammar import make2
from scan import sentences
from textmodel import Vec
from feats_text import words
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import *
r=random.Random(21);A=pd.read_pickle('/home/claude/js/job.pkl')
hg=set(random.Random(77).sample(sorted(set(A.g)),len(set(A.g))//6))       # companies kept aside to count false alarms
d=pd.read_pickle('/home/claude/js/msg2.pkl');p=[make(r) for _ in range(10000)]+[make2(r) for _ in range(26000)]
leg=A[(A.y==0)&A.src.isin(['emscad','glassdoor2020'])&~A.g.isin(hg)].sample(frac=1,random_state=3)
allS=[];Sg=[]
for t,g in zip(leg.text,leg.g):
    s=sentences(t)
    for x in s: allS.append(x);Sg.append(g)
print('legit sentences',len(allS));o=list(range(len(allS)));r.shuffle(o);pick=o[:14000];pool=o[14000:120000]
import final_exam as X1,final_exam2 as X2,final_exam3 as X3,final_exam4 as X4,final_exam5 as X5,more_messages3 as M3,more_ads as MA,more_messages as MM,more_messages2 as M2
from slots import noise,fill
from pools import EN_OFFER,UR_OFFER
# the first two exams became practice material; the third one stays outside
own=[(t,y,n) for X in(X1,X2,X3,X4,X5) for y,T,n in((1,X.MSG_SCAM,5),(1,X.JOB_SCAM,5),(0,X.MSG_REAL,5),(0,X.JOB_REAL,5)) for t in T]+[(t,1,16) for t in MM.SCAM+M2.SCAM+MA.SCAM+M3.SCAM]+[(t,1,15) for t in MA.SCAM_AD]+[(t,0,15) for t in MA.REAL_AD]+[(t,0,16) for t in MM.REAL+M2.REAL+MA.REAL+M3.REAL]
nx=0
for t,y,n in own:
    for k in range(n):
        q=fill(t,r)
        if n==16 and k>8: q=q+'. '+fill(r.choice(MM.SCAM+M2.SCAM if y and r.random()<.5 else MM.REAL+M2.REAL if not y else EN_OFFER+UR_OFFER+MM.REAL),r)   # two ideas in one message
        p.append((noise(q,r),y));nx+=1
print('extra hand-written',nx)
W0=list(d.W)+[words(t) for t,_ in p];y0=np.r_[d.y.values,[a for _,a in p]];s0=list(d.src)+['pool']*(len(p)-nx)+['pool2']*nx;g0=list(d.g)+['pool']*len(p)
fw=lambda src:np.array([.5 if s=='pool' else 1 if s=='pool2' else .4 if s.startswith('own') else 3 if s=='real_jobscam' else 1.5 if s=='hard' else 1 for s in src])
pw=[words(allS[i]) for i in pool]
for rnd in range(2):
    W=W0+[words(allS[i]) for i in pick];y=np.r_[y0,np.zeros(len(pick),int)];src=s0+['sent']*14000+['hard']*(len(pick)-14000)
    v=Vec().fit(W);m=LinearSVC(C=.5).fit(v.transform(W),y,fw(src));s=m.decision_function(v.transform(pw))
    new=[pool[i] for i in np.argsort(-s)[:2500] if s[i]>-.6];print('round',rnd,'hard found',len(new),[allS[i][:90] for i in new[:12]])
    pick=list(dict.fromkeys(pick+new))
W=W0+[words(allS[i]) for i in pick];y=np.r_[y0,np.zeros(len(pick),int)];src=np.array(s0+['sent']*14000+['hard']*(len(pick)-14000),dtype=object);g=np.array(g0+['s'+str(Sg[i])[:80] for i in pick],dtype=object);wt=fw(src)
# cross-check: a phrase-pool message is only ever used for training
real=np.where((src!='pool')&(src!='pool2'))[0];z=np.zeros(len(W));pi=np.where((src=='pool')|(src=='pool2'))[0]
for a,b in StratifiedGroupKFold(5,shuffle=True,random_state=1).split(real,y[real],g[real]):
    tr=np.r_[real[a],pi];Wt=[W[i] for i in tr];vv=Vec().fit(Wt);mm=LinearSVC(C=.5).fit(vv.transform(Wt),y[tr],wt[tr]);z[real[b]]=mm.decision_function(vv.transform([W[i] for i in real[b]]))
cal=LogisticRegression(C=1e3).fit(z[real][:,None],y[real],np.where(src[real]=='hard',.3,1));a,b=float(cal.coef_[0,0]),float(cal.intercept_[0]);print('calibration',a,b)
q=1/(1+np.exp(-(a*z+b)));e=np.array([i for i in real if src[i] not in('sent','hard')]);qq=q[e]>.5
M=dict(n=len(e),acc=accuracy_score(y[e],qq),P=precision_score(y[e],qq),R=recall_score(y[e],qq),F1=f1_score(y[e],qq),AP=average_precision_score(y[e],q[e]),cm=confusion_matrix(y[e],qq).tolist(),by={s:[int((src[e]==s).sum()),float((qq==y[e])[src[e]==s].mean())] for s in sorted(set(src[e]))},counts=pd.Series(src).value_counts().to_dict(),n_train=len(W));print(M)
TX=list(d.text)+[t for t,_ in p]+[allS[i] for i in pick]
assert len(TX)==len(W)
pickle.dump(dict(W=W,y=y,wt=wt,TX=TX,src=src,g=g),open('/home/claude/js/msg_train.pkl','wb'))
v=Vec().fit(W);m=LinearSVC(C=.5).fit(v.transform(W),y,wt)
pickle.dump(dict(v=v,coef=m.coef_[0],b=float(m.intercept_[0]),cal=(a,b),M=M,hold=hg,oof=(y[e],q[e])),open('/home/claude/js/msg_model.pkl','wb'))
