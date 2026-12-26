"""Shrinks the three models (keeps the strongest features, trains again) and writes them for the browser."""
import pickle,numpy as np,pandas as pd,json,base64,random,re,sys
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize
from sklearn.metrics import *
from feats_text import *
OUT='/home/claude/jobscan/js/models/'
def pack(name,vocab,idf,w,b,cal,extra={}):
    q=lambda a:(float(np.abs(a).max())/32000 or 1)
    si,sw=q(idf),q(w);enc=lambda a,s:base64.b64encode(np.round(a/s).astype('<i2').tobytes()).decode()
    o=dict(v='\n'.join(vocab),i=enc(idf,si),w=enc(w,sw),si=si,sw=sw,b=b,c=cal,**extra)
    s=f'window.JS_MODELS=window.JS_MODELS||{{}};window.JS_MODELS.{name}='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n'
    open(OUT+name+'.js','w').write(s);print(name,len(vocab),len(s.encode())//1024,'KB')
def top(names,score,n): return sorted(names[np.argsort(-score)[:n]].tolist())
which=sys.argv[1:] or['msg','job','url']
if 'msg' in which:
    T=pickle.load(open('/home/claude/js/msg_train.pkl','rb'));W,y,wt=T['W'],T['y'],T['wt'];M=pickle.load(open('/home/claude/js/msg_model.pkl','rb'));v=M['v'];nw=len(v.w.vocabulary_)
    s=np.abs(M['coef'])*np.r_[v.w.idf_,v.c.idf_]
    f=np.asarray((np.abs(v.transform(W))).mean(0)).ravel()**.35;s=s*f
    vw=top(v.w.get_feature_names_out(),s[:nw],18000);vc=top(v.c.get_feature_names_out(),s[nw:],24000)
    tw=TfidfVectorizer(analyzer=tok_words,vocabulary=vw,sublinear_tf=True,dtype=np.float32);tc=TfidfVectorizer(analyzer=tok_chars,vocabulary=vc,sublinear_tf=True,dtype=np.float32)
    import scipy.sparse as sp
    X=sp.hstack([tw.fit_transform(W),tc.fit_transform(W)]).tocsr();m=LinearSVC(C=.5).fit(X,y,wt);old=v.transform(W)@M['coef']+M['b'];print('agree with full model',np.mean((old>0)==(m.decision_function(X)>0)),'corr',np.corrcoef(old,m.decision_function(X))[0,1])
    pack('msg',vw+vc,np.r_[tw.idf_,tc.idf_],m.coef_[0],float(m.intercept_[0]),M['cal'],dict(nw=len(vw)))
    pickle.dump(dict(tw=tw,tc=tc,m=m,cal=M['cal']),open('/home/claude/js/msg_small.pkl','wb'))
if 'job' in which:
    D=pickle.load(open('/home/claude/js/job_model.pkl','rb'));A=pd.read_pickle('/home/claude/js/job.pkl');A=A[A.src.isin(['emscad','emscad_short','glassdoor2020','glassdoor2020_short','own_ad'])];W=list(A.W);y=A.y.values
    X=D['v'].transform(W);s=np.abs(D['coef'])*np.asarray(X.mean(0)).ravel()**.35;vw=top(D['v'].get_feature_names_out(),s,36000)
    tw=TfidfVectorizer(analyzer=tok_words,vocabulary=vw,sublinear_tf=True,dtype=np.float32);X2=tw.fit_transform(W);m=LinearSVC(C=1).fit(X2,y);old=X@D['coef']+D['b'];print('agree',np.mean((old>0)==(m.decision_function(X2)>0)),np.corrcoef(old,m.decision_function(X2))[0,1])
    pack('job',vw,tw.idf_,m.coef_[0],float(m.intercept_[0]),D['cal'],dict(nw=len(vw)));pickle.dump(dict(tw=tw,m=m,cal=D['cal']),open('/home/claude/js/job_small.pkl','wb'))
if 'url' in which:
    X,y,sp_,src,U,V=pickle.load(open('/home/claude/js/url.pkl','rb'));tr=np.where(sp_!='test')[0];te=np.where(sp_=='test')[0]
    m=LogisticRegression(C=5,solver='liblinear').fit(X[tr],y[tr]);full=m.predict_proba(X[te])[:,1]
    s=np.abs(m.coef_[0])*np.asarray(X[tr].mean(0)).ravel()**.4;k=np.sort(np.argsort(-s)[:32000]);Z=X.copy();Z.data[:]=1;Z=normalize(Z[:,k]);m2=LogisticRegression(C=5,solver='liblinear').fit(Z[tr],y[tr]);p=m2.predict_proba(Z[te])[:,1]
    for n,q in(('full',full),('small',p)):print(n,'acc',accuracy_score(y[te],q>.5),'P',precision_score(y[te],q>.5),'R',recall_score(y[te],q>.5),'F1',f1_score(y[te],q>.5),'AUC',roc_auc_score(y[te],q))
    by={s:[int((src[te]==s).sum()),float(((p>.5)==y[te])[src[te]==s].mean())] for s in np.unique(src)};print(by)
    pack('url',list(V[k]),np.ones(len(k)),m2.coef_[0],float(m2.intercept_[0]),(1,0),dict(nw=len(k)))
    pickle.dump(dict(k=k,V=V[k],m=m2,p=p,y=y[te],U=[U[i] for i in te],by=by,n_train=len(tr)),open('/home/claude/js/url_small.pkl','wb'))
