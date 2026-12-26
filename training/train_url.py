import sys,random,numpy as np,collections,time,pickle
from url_data import load,group,regdom
from feats_url import tokens
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.preprocessing import normalize
from sklearn.linear_model import LogisticRegression,SGDClassifier
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import BernoulliNB
from sklearn.metrics import *
random.seed(5)
d,pop=load()
def cap(L,per,n):
    c=collections.Counter();o=[]
    L=sorted(set(L));random.shuffle(L)
    for u in L:
        g=regdom(u)
        if c[g]<per and 4<len(u): c[g]+=1;o.append(u)
        if len(o)>=n: break
    return o
bad=set(d['phish_links'])|set(d['phish_domains'])|set(d['phish_old'])
S=[]
for k,per,n,y in [('phish_links',25,42000,1),('phish_domains',400,75000,1),('phish_old',5,9000,1),('crux',60,85000,0),('jobs',400,6000,0),('legit_old',30,14000,0),('legit_paths',30,40000,0)]:
    a=[u for u in cap(d[k],per,n) if y or u not in bad]; S+=[(u,y,k) for u in a]; print(k,len(a))
seen={};R=[]
for u,y,k in S:
    if u.lower() in seen: continue
    seen[u.lower()]=1;R.append((u,y,k))
gs=sorted({group(u) for u,_,_ in R});random.shuffle(gs);n=len(gs)
part={g:('test' if i<n*.15 else 'val' if i<n*.25 else 'train') for i,g in enumerate(gs)}
sp=np.array([part[group(u)] for u,_,_ in R]);y=np.array([r[1] for r in R]);src=np.array([r[2] for r in R]);U=[r[0] for r in R]
print(len(R),y.mean(),collections.Counter(sp))
t=time.time();cv=CountVectorizer(analyzer=tokens,binary=True,min_df=25,dtype=np.float32);
tr=np.where(sp=='train')[0];X=normalize(cv.fit(U[i] for i in tr).transform(U));print(X.shape,time.time()-t)
pickle.dump((X,y,sp,src,U,cv.get_feature_names_out()),open('/home/claude/js/url.pkl','wb'))
