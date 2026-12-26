# false alarms of the finished browser engine on 956 adverts from Indeed (2024). Never used in training.
from run_js import run
import pandas as pd,random
from job_data import short
A=pd.read_pickle('/home/claude/js/job.pkl');I=A[A.src=='indeed2024'];r=random.Random(8);S=short(I,r,900)
for n,T in(('full adverts',list(I.text)),('first sentences only',list(S.text))):
    R=run("console.log(JSON.stringify(IN.map(t=>{const r=JobScan.checkText(t);const g=n=>(r.parts.find(p=>p.name.includes(n))||{p:0}).p;return [r.p,g('Style'),g('whole text'),g('sentence'),g('Links'),r.parts.find(p=>p.quote!==undefined).quote||'']})))",T)
    d=pd.DataFrame(R,columns=['p','doc','msg','sent','link','q']);print(n,len(d));print(pd.DataFrame({t:(d.drop(columns='q')>=t).mean() for t in(.35,.5,.65)}).round(3))
    print(d.sort_values('sent',ascending=False).q.str[:110].head(8).tolist());print(d[d.link>.5].shape)
