import pandas as pd,numpy as np,random,time,pickle
from job_data import emscad,modern,short
from textmodel import Vec
from feats_text import words
from nn import fit,predict
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import ComplementNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import *
r=random.Random(4);d=pd.read_pickle('/home/claude/js/msg.pkl')
E=emscad();g,_=modern();a=short(E[E.y==0],r,1500);b=short(g,r,400);a.src=b.src='job_text'
d=pd.concat([d,a,b],ignore_index=True);d['W']=d.text.map(words);d=d[d.W.str.len()>0].reset_index(drop=True);d.to_pickle('/home/claude/js/msg2.pkl')
W=d.W.values;y=d.y.values;sw=np.where(d.src.str.startswith('own'),.35,1.);sw=np.where(d.src=='real_jobscam',3,sw)
print(len(d),y.mean());P={k:np.zeros(len(d)) for k in['Naive Bayes','Linear SVM','Random forest','Logistic regression','Neural network']}
for f,(tr,te) in enumerate(StratifiedGroupKFold(5,shuffle=True,random_state=1).split(W,y,d.g)):
    t=time.time();v=Vec().fit(W[tr]);X=v.transform(W);
    P['Naive Bayes'][te]=ComplementNB(alpha=.3).fit(X[tr],y[tr],sw[tr]).predict_proba(X[te])[:,1]
    s=LinearSVC(C=.5).fit(X[tr],y[tr],sw[tr]).decision_function(X[te]);P['Linear SVM'][te]=1/(1+np.exp(-2*s))
    P['Random forest'][te]=RandomForestClassifier(150,n_jobs=2,min_samples_leaf=2,max_features=.02 if 0 else 'sqrt').fit(X[tr],y[tr],sw[tr]).predict_proba(X[te])[:,1]
    P['Logistic regression'][te]=LogisticRegression(C=12,solver='liblinear').fit(X[tr],y[tr],sw[tr]).predict_proba(X[te])[:,1]
    m,_=fit(X,y,tr,te[:10] if 0 else tr[:500],ep=6,d=16,h=16,lr=4e-3,sw=sw,log=False,bs=64);P['Neural network'][te]=predict(m,X,te)
    print('fold',f,round(time.time()-t),flush=True)
P['LR + NN']=(P['Logistic regression']+P['Neural network'])/2
for k,p in P.items():
    q=p>.5;print(f'{k:20s} acc {accuracy_score(y,q):.4f} P {precision_score(y,q):.4f} R {recall_score(y,q):.4f} F1 {f1_score(y,q):.4f} AP {average_precision_score(y,p):.4f}',{s:round(float((q[i]==y[i]).mean()),3) for s,i in d.groupby(['src']).indices.items()})
pickle.dump(P,open('/home/claude/js/msg_cv.pkl','wb'))
