"""Writes the test results and the examples of the live demo for the website."""
import pickle,numpy as np,json,random,re
from sklearn.metrics import *
from slots import fill
import own_messages as A,more_messages as B,more_messages2 as C,more_ads as D,more_messages3 as M3
OUT='/home/claude/jobscan/js/'
sg=lambda z:1/(1+np.exp(-z));T=[t/100 for t in range(5,100,5)]
def curve(y,p): return dict(pos=int((y==1).sum()),neg=int((y==0).sum()),tp=[int(((p>=t)&(y==1)).sum()) for t in T],fp=[int(((p>=t)&(y==0)).sum()) for t in T],auc=round(float(roc_auc_score(y,p)),3))
a,b,HH=pickle.load(open('/home/claude/js/cv_ens.pkl','rb'));tr=pickle.load(open('/home/claude/js/msg_train.pkl','rb'));y,src=tr['y'],tr['src'];cal=pickle.load(open('/home/claude/js/msg_model.pkl','rb'))['cal']
e=np.array([i for i in range(len(y)) if src[i] not in('pool','pool2','sent','hard')]);p=sg((cal[0]*a+cal[1]+b)/2)
J=pickle.load(open('/home/claude/js/job_model.pkl','rb'));U=pickle.load(open('/home/claude/js/url_small.pkl','rb'))
m=dict(message=curve(y[e],p[e]),job=curve(J['oof'][0],J['oof'][1]),link=curve(U['y'],U['p']),loss=[round(x,4) for x in pickle.load(open('/home/claude/js/loss.pkl','rb'))],n_train=len(y))
for s in('real_jobscam','roman_urdu','gateway_phish','uci'): i=e[src[e]==s];print(s,len(i),((p[i]>.5)==y[i]).mean())
for k in('message','job','link'):
    c=m[k];i=9;print(k,c['pos'],c['neg'],'acc',(c['tp'][i]+c['neg']-c['fp'][i])/(c['pos']+c['neg']),'P',c['tp'][i]/(c['tp'][i]+c['fp'][i]),'R',c['tp'][i]/c['pos'],c['auc'])
open(OUT+'metrics.js','w').write('window.METRICS='+json.dumps(m,separators=(',',':'))+';\n')
from pools import make
r=random.Random(12);L=[(fill(t,r),y) for X in(A,B) for y,Z in((1,X.SCAM),(0,X.REAL)) for t in Z]+[make(r) for _ in range(900)]
seen=set();L=[(re.sub(r'\s+',' ',t),y) for t,y in L if len(t)<220 and not (t in seen or seen.add(t))];r.shuffle(L);L=L[:1000];print('demo',len(L),sum(y for _,y in L))
open(OUT+'demo-data.js','w').write('/* Example messages for the live training demo, written for this project. 1 = scam. */\nwindow.DEMO='+json.dumps([[y,t] for t,y in L],ensure_ascii=False,separators=(',',':'))+';\n')
