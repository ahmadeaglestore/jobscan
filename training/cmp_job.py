import pandas as pd,numpy as np,random,time,pickle
from job_data import *
from pools import make
from feats_text import words,tok_words
from nn import fit,predict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import ComplementNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import *
r=random.Random(11);E=emscad();G,I=modern();print(len(E),E.y.sum(),len(G),len(I))
idx=list(range(len(RED)));r.shuffle(idx);rte=[RED[i] for i in idx[:7]];rtr=[RED[i] for i in idx[7:]]
ids=list(range(len(SAFE)));r.shuffle(ids);ste=[SAFE[i] for i in ids[:5]];strn=[SAFE[i] for i in ids[5:]]
o=own(r);p=pd.DataFrame([make(r) for _ in range(2500)],columns=['text','y']);p['src']='pool';p['g']='pool'
g2=G.sample(3000,random_state=1)
base=pd.concat([E,g2],ignore_index=True)
extra=[short(E,r,5000),short(g2,r,800),inject(base,rtr,1,'red',r,2600),inject(base,strn,0,'safe',r,2200)]
test=[inject(base,rte,1,'redtest',r,500),inject(base,ste,0,'safetest',r,400),I]
A=pd.concat([E,g2,o,p]+extra+test,ignore_index=True)
t=time.time();A['W']=A.text.map(words);print('words',time.time()-t);A['g']=A.g.fillna('x');A.to_pickle('/home/claude/js/job.pkl')
