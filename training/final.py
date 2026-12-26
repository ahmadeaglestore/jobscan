from run_js import run;import sys
import final_exam as A,final_exam2 as B
import pandas as pd,random
res={}
for nm,E in(('exam1 (used while improving)',A),('exam2 (never used)',B),('exam3',__import__('final_exam3')),('exam4',__import__('final_exam4')),('exam5',__import__('final_exam5')),('exam6 (never used)',__import__('final_exam6'))):
    if len(sys.argv)>1 and nm[4]!=sys.argv[1]:continue
    for k in('MSG_SCAM','MSG_REAL','JOB_SCAM','JOB_REAL'):
        T=getattr(E,k);R=run("console.log(JSON.stringify(IN.map(t=>{const r=JobScan.checkText(t);return [r.p,r.band,r.flags.map(f=>f.id).join(' ')]})))",T);y='SCAM' in k
        print(nm,k,'right side of 50%%: %d/%d'%(sum((r[0]>=.5)==y for r in R),len(T)),{b:sum(r[1]==b for r in R) for b in('scam','unsure','ok')})
        for t,r in zip(T,R):
            if (r[0]>=.5)!=y or (not y and r[2]):print('   %.2f [%s] %s'%(r[0],r[2],t[:110]))
