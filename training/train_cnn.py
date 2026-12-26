import pickle,numpy as np,sys
from cnn import *
import final_exam6 as X3
T=pickle.load(open('/home/claude/js/msg_train.pkl','rb'));TK,c=build(T['TX']);y=T['y'];wt=T['wt']
J=json.load(open('/home/claude/js/wv/package/wink-embeddings-sg-100d.json'));order=J['words'] if isinstance(J['words'],list) else list(J['words']);vec=J['vectors'];del J
from roman import M
keep=[w for w in order[:26000] if w.isalpha() and w.islower()]+[w for w,n in c.items() if n>=3 and w in vec]+[w for v in M.values() for w in v.split() if w in vec]
keep=[w for w in dict.fromkeys(keep) if w not in SPEC];print('vocab',len(keep))
E=np.zeros((2+len(SPEC)+len(keep),100),dtype=np.float32);V={w:i+2 for i,w in enumerate(SPEC+keep)}
for w in keep:v=np.array(vec[w][:100],dtype=np.float32);E[V[w]]=v/np.linalg.norm(v)*4
pickle.dump((V,E),open('/home/claude/js/cnn_vocab.pkl','wb'))
X=ids(TK,V);print('unknown share',np.mean([a==1 for x in X for a in x]))
Q=[(k,ids([nettok(t) for t in getattr(X3,k)],V),int('SCAM' in k)) for k in('MSG_SCAM','MSG_REAL','JOB_SCAM','JOB_REAL')]
def cb(m):return ' '.join(f"{k}:{((pred(m,q)>0)==b).sum()}/{len(q)}" for k,q,b in Q)
m,H=train(E,len(SPEC),X,y,wt,ep=7,cb=None);torch.save(m.state_dict(),'/home/claude/js/cnn.pt');pickle.dump(H,open('/home/claude/js/loss.pkl','wb'))
