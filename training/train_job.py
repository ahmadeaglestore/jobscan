"""Job-advert model: reads the whole advert."""
import pandas as pd,numpy as np,pickle
from feats_text import tok_words
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import *
A=pd.read_pickle('/home/claude/js/job.pkl');s=np.array(list(A.src));k=np.isin(s,['emscad','emscad_short','glassdoor2020','glassdoor2020_short','own_ad']);A=A[k].reset_index(drop=True);s=s[k];y=A.y.values;W=np.array(list(A.W),dtype=object)
mk=lambda:TfidfVectorizer(analyzer=tok_words,min_df=3,sublinear_tf=True,max_features=80000,dtype=np.float32)
z=np.zeros(len(A))
for a,b in StratifiedGroupKFold(5,shuffle=True,random_state=2).split(W,y,A.g):
    v=mk();m=LinearSVC(C=1).fit(v.fit_transform(W[a]),y[a]);z[b]=m.decision_function(v.transform(W[b]))
c=LogisticRegression(C=1e3).fit(z[s=='emscad'][:,None],y[s=='emscad']);a0,b0=float(c.coef_[0,0]),float(c.intercept_[0]);print('cal',a0,b0)
v=mk();X=v.fit_transform(W);m=LinearSVC(C=1).fit(X,y);co=m.coef_[0]
e=s=='emscad';q=1/(1+np.exp(-(a0*z+b0)));M={}
for t in(.2,.3,.35,.4,.5):
    h=q[e]>t;M[t]=dict(acc=accuracy_score(y[e],h),P=precision_score(y[e],h),R=recall_score(y[e],h),F1=f1_score(y[e],h),cm=confusion_matrix(y[e],h).tolist());print(t,M[t])
pickle.dump(dict(v=v,coef=co,b=float(m.intercept_[0]),cal=(a0,b0),M=M,AP=average_precision_score(y[e],q[e]),AUC=roc_auc_score(y[e],q[e]),oof=(y[e],q[e],A.text[e].tolist(),A.g[e].tolist()),n=int(e.sum())),open('/home/claude/js/job_model.pkl','wb'))
