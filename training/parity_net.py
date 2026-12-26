from run_js import run
from cnn import *
from nettok import nettok
import final_exam3 as X,random,pandas as pd,torch
V,E=pickle.load(open('/home/claude/js/cnn_vocab.pkl','rb'));m=CNN(E,len(SPEC));m.load_state_dict(torch.load('/home/claude/js/cnn.pt'))
T=X.MSG_SCAM+X.MSG_REAL+X.JOB_SCAM+random.Random(1).sample(list(pd.read_pickle('/home/claude/js/msg2.pkl').text),600)
r=run("const t=Date.now();const a=IN.map(x=>JobScanCore.netRaw(x)),b=IN.map(x=>JobScanCore.netWords(x));console.log(JSON.stringify([a,b,Date.now()-t]))",T)
p=np.array([pred(m,ids([nettok(t)],V))[0] for t in T]);print('net: tokens differ',sum(nettok(t)!=b for t,b in zip(T,r[1])),'max diff',np.abs(p-np.array(r[0])).max(),r[2],'ms')
