import pandas as pd,numpy as np,pickle,time,sys
from feats_text import tok_words
from nn import fit,predict
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import ComplementNB
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import *
A=pd.read_pickle('/home/claude/js/job.pkl');W=A.W.values;y=A.y.values;src=np.array(list(A.src))
hold=np.isin(src,['redtest','safetest','indeed2024']);em=src=='emscad'
wt=np.ones(len(A));wt[np.char.startswith(src,'own')]=.6;wt[src=='pool']=.5
main=np.where(~hold)[0];P={};H={}
for f,(a,b) in enumerate(StratifiedGroupKFold(5,shuffle=True,random_state=2).split(main,y[main],A.g.values[main])):
    tr,te=main[a],main[b]; bg=set(A.g.values[te])
    ho=np.where(hold)[0]; t=time.time()
    v=TfidfVectorizer(analyzer=tok_words,min_df=3,sublinear_tf=True,max_features=80000,dtype=np.float32).fit(W[tr]);X=v.transform(W)
    def put(k,q,h):
        P.setdefault(k,np.zeros(len(A)))[te]=q;H.setdefault(k,np.zeros(len(A)))[ho]+=h/5
    sg=lambda s:1/(1+np.exp(-2.5*s))
    m=LinearSVC(C=1).fit(X[tr],y[tr],wt[tr]);put('Linear SVM',sg(m.decision_function(X[te])),sg(m.decision_function(X[ho])))
    for C,cw in((30,None),(30,'balanced')):
        m=LogisticRegression(C=C,solver='liblinear',class_weight=cw).fit(X[tr],y[tr],wt[tr]);put('LR'+('' if cw is None else ' bal'),m.predict_proba(X[te])[:,1],m.predict_proba(X[ho])[:,1])
    m=ComplementNB(alpha=.1).fit(X[tr],y[tr],wt[tr]);put('NB',m.predict_proba(X[te])[:,1],m.predict_proba(X[ho])[:,1])
    m=RandomForestClassifier(200,n_jobs=2,min_samples_leaf=1).fit(X[tr],y[tr],wt[tr]);put('RF',m.predict_proba(X[te])[:,1],m.predict_proba(X[ho])[:,1])
    m,_=fit(X,y,tr,tr[:400],ep=5,d=24,h=24,lr=4e-3,sw=wt,log=False,bs=64,pos=1.5);put('NN',predict(m,X,te),predict(m,X,ho))
    print(f,X.shape,round(time.time()-t),flush=True)
P['SVM+RF']=(P['Linear SVM']+P['RF'])/2;H['SVM+RF']=(H['Linear SVM']+H['RF'])/2
P['SVM+NN']=(P['Linear SVM']+P['NN'])/2;H['SVM+NN']=(H['Linear SVM']+H['NN'])/2
for k in P:
    p=P[k][em];yy=y[em];f=[(f1_score(yy,p>t),t) for t in np.arange(.1,.8,.05)];b=max(f)
    q=p>.5
    print(f'{k:11s} EMSCAD AP {average_precision_score(yy,p):.3f} AUC {roc_auc_score(yy,p):.3f} @.5 P {precision_score(yy,q):.3f} R {recall_score(yy,q):.3f} F1 {f1_score(yy,q):.3f} best F1 {b[0]:.3f}@{b[1]:.2f} | red caught {(H[k][src=="redtest"]>.5).mean():.2f} safe FP {(H[k][src=="safetest"]>.5).mean():.3f} indeed FP {(H[k][src=="indeed2024"]>.5).mean():.3f} own {((P[k]>.5)==y)[src=="own_ad"].mean():.2f} short scam R {(P[k][(src=="emscad_short")&(y==1)]>.5).mean():.2f}')
pickle.dump((P,H),open('/home/claude/js/job_cv.pkl','wb'))
