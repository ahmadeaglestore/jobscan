"""5-fold check of the finished message model (word model + neural network together). Hand-written helper lines are training only."""
import pickle,numpy as np
from cnn import *
from textmodel import Vec
from sklearn.svm import LinearSVC
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import *
T=pickle.load(open('/home/claude/js/msg_train.pkl','rb'));V,E=pickle.load(open('/home/claude/js/cnn_vocab.pkl','rb'));y,wt,src,g=T['y'],T['wt'],T['src'],T['g'];W=T['W'];X=ids([nettok(t) for t in T['TX']],V)
real=np.where((src!='pool')&(src!='pool2'))[0];pi=np.where((src=='pool')|(src=='pool2'))[0];A=np.zeros(len(y));B=np.zeros(len(y));HH=[]
for a,b in StratifiedGroupKFold(5,shuffle=True,random_state=1).split(real,y[real],g[real]):
    tr=np.r_[real[a],pi];te=real[b];v=Vec().fit([W[i] for i in tr]);A[te]=LinearSVC(C=.5).fit(v.transform([W[i] for i in tr]),y[tr],wt[tr]).decision_function(v.transform([W[i] for i in te]))
    m,h=train(E,len(SPEC),[X[i] for i in tr],y[tr],wt[tr],ep=5);B[te]=pred(m,[X[i] for i in te]);HH.append(h)
pickle.dump((A,B,HH),open('/home/claude/js/cv_ens.pkl','wb'))
e=np.array([i for i in real if src[i] not in('sent','hard')])
for n,z in(('svm',A*5),('cnn',B),('both',(A*5+B)/2)):
    q=z[e]>0;print(n,accuracy_score(y[e],q),precision_score(y[e],q),recall_score(y[e],q),f1_score(y[e],q),average_precision_score(y[e],z[e]),confusion_matrix(y[e],q).tolist())
