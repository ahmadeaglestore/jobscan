"""Neural network for messages and sentences: word vectors -> filters of 1-5 words -> strongest match -> decision."""
import json,numpy as np,torch,time,pickle
from torch import nn
from nettok import nettok
torch.set_num_threads(2)
SPEC=['xfreemail','xemail','xurl','xphone','xchat','xshort','xhandle','xmoney','xpercent','xnum','!!']
def vectors(words_):
    J=json.load(open('/home/claude/js/wv/package/wink-embeddings-sg-100d.json'))['vectors'];return {w:np.array(J[w][:100],dtype=np.float32) for w in words_ if w in J}
class CNN(nn.Module):
    def __init__(s,E,nspec,f=64,h=64,D=64):
        super().__init__();s.E=nn.Embedding.from_pretrained(torch.tensor(E),freeze=True)     # 0=pad,1=unknown
        s.spec=nn.Parameter(torch.randn(nspec,E.shape[1])*.3);s.ns=nspec;s.unk=nn.Parameter(torch.zeros(E.shape[1]))
        s.P=nn.Linear(E.shape[1],D);s.C=nn.ModuleList([nn.Conv1d(D,f,k,padding=k-1) for k in(1,2,3,4,5)]);s.h=nn.Linear(5*f+D,h);s.o=nn.Linear(h,1);s.d1=nn.Dropout(.2);s.d2=nn.Dropout(.5)
    def forward(s,x):
        e=s.E(x);sp=(x>=2)&(x<2+s.ns);e=e+0
        e[sp]=s.spec[x[sp]-2];e[x==1]=s.unk
        m=(x>0).float()[:,:,None];e=torch.tanh(s.P(s.d1(e)))*m;c=e.transpose(1,2)
        L=[torch.relu(k(c)).amax(2) for k in s.C]+[e.sum(1)/m.sum(1).clamp(min=1)]
        return s.o(s.d2(torch.relu(s.h(s.d2(torch.cat(L,1))))))[:,0]
def build(TX):
    T=[nettok(t) for t in TX];import collections
    c=collections.Counter(w for t in T for w in t);return T,c
def make_vocab(extra=0):pass
def ids(T,V,maxlen=120):return [np.array([V.get(w,1) for w in t[:maxlen]] or [1],dtype=np.int64) for t in T]
def pad(L):
    n=max(max(map(len,L)),5);o=np.zeros((len(L),n),dtype=np.int64)
    for i,a in enumerate(L):o[i,:len(a)]=a
    return torch.from_numpy(o)
def pred(m,X,bs=512):
    m.eval();o=np.zeros(len(X));od=np.argsort([len(a) for a in X])
    with torch.no_grad():
        for k in range(0,len(X),bs):i=od[k:k+bs];o[i]=m(pad([X[j] for j in i])).numpy()
    return o
def train(E,nspec,X,y,wt,ep=6,bs=64,lr=1e-3,seed=0,wdrop=.12,cb=None):
    torch.manual_seed(seed);r=np.random.default_rng(seed);m=CNN(E,nspec);op=torch.optim.AdamW([p for p in m.parameters() if p.requires_grad],lr=lr,weight_decay=1e-3);ln=np.array([len(a) for a in X]);H=[]
    N=len(X)//bs+1;sch=torch.optim.lr_scheduler.OneCycleLR(op,max_lr=lr*2,total_steps=ep*(N+2))
    for e in range(ep):
        m.train();t=time.time();od=np.lexsort((r.random(len(X)),(ln+r.integers(0,6,len(X)))//4));B=[od[k:k+bs] for k in range(0,len(od),bs)];r.shuffle(B);tot=0
        for b in B:
            x=pad([X[j] for j in b]);x[(torch.rand(x.shape)<wdrop)&(x>0)]=1;yy=torch.from_numpy(y[b].astype(np.float32));w=torch.from_numpy(wt[b].astype(np.float32))
            l=(nn.functional.binary_cross_entropy_with_logits(m(x),yy*.96+.02,reduction='none')*w).mean();op.zero_grad();l.backward();op.step();sch.step();tot+=l.item()
        H.append(tot/len(B));print(f' epoch {e+1} loss {tot/len(B):.4f} {time.time()-t:.0f}s',cb(m) if cb else '',flush=True)
    return m,H
