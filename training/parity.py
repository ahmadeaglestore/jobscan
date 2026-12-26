import json,pickle,random,subprocess,numpy as np,pandas as pd,scipy.sparse as sp
from feats_text import words;from scan import sentences;from feats_url import tokens
import final_exam as F1
r=random.Random(3);d=pd.read_pickle('/home/claude/js/msg2.pkl');A=pd.read_pickle('/home/claude/js/job.pkl')
T=r.sample(list(d.text),1500)+F1.MSG_SCAM+F1.MSG_REAL;J=r.sample(list(A.text),300);U=pickle.load(open('/home/claude/js/url_small.pkl','rb'));Ui=r.sample(range(len(U['U'])),3000)
json.dump(dict(T=T,J=J,U=[U['U'][i] for i in Ui]),open('/tmp/par.json','w'))
js=r'''const fs=require('fs');globalThis.window=globalThis;const D='/home/claude/jobscan/js/';for(const f of['models/msg.js','models/job.js','models/url.js','models/sites.js','engine.js'])eval(fs.readFileSync(D+f,'utf8'));
const P=JSON.parse(fs.readFileSync('/tmp/par.json')),C=JobScanCore;let t=Date.now();const o={T:P.T.map(x=>C.textScore('msg',x)),W:P.T.map(x=>C.words(x)),J:P.J.map(x=>C.textScore('job',x)),S:P.J.map(x=>C.sentences(x)),U:P.U.map(x=>C.linkRaw(x).p)};fs.writeFileSync('/tmp/par_out.json',JSON.stringify(o));console.log('ms',Date.now()-t)'''
open('/tmp/par.js','w').write(js);print(subprocess.run(['node','/tmp/par.js'],capture_output=True,text=True))
O=json.load(open('/tmp/par_out.json'));sg=lambda s:1/(1+np.exp(-s))
m=pickle.load(open('/home/claude/js/msg_small.pkl','rb'));W=[words(t) for t in T];p=sg(m['cal'][0]*m['m'].decision_function(sp.hstack([m['tw'].transform(W),m['tc'].transform(W)]).tocsr())+m['cal'][1])
print('words differ',sum(a!=b for a,b in zip(W,O['W'])),[(a,b) for a,b in zip(W,O['W']) if a!=b][:2]);print('msg max diff',np.abs(p-O['T']).max(),(np.abs(p-O['T'])>.01).sum())
j=pickle.load(open('/home/claude/js/job_small.pkl','rb'));p=sg(j['cal'][0]*j['m'].decision_function(j['tw'].transform([words(t) for t in J]))+j['cal'][1]);print('job',np.abs(p-O['J']).max());print('sent differ',sum(sentences(a)!=b for a,b in zip(J,O['S'])))
print('url',np.abs(U['p'][Ui]-O['U']).max())
