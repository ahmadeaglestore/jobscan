"""Well-known sites (Chrome UX report, top 50,000) stored as 32-bit hashes, so the list is small."""
from url_data import *
import collections,base64,numpy as np
d,pop=load();bad=collections.Counter(regdom(x) for k in('phish_links','phish_domains') for x in set(d[k]))
KEEP='google.com microsoft.com linkedin.com indeed.com facebook.com instagram.com youtube.com amazon.com apple.com glassdoor.com upwork.com fiverr.com rozee.pk mustakbil.com greenhouse.io lever.co myworkdayjobs.com smartrecruiters.com workable.com ashbyhq.com icims.com bayt.com naukri.com monster.com ziprecruiter.com oraclecloud.com jobstreet.com simplyhired.com wellfound.com hiringcafe.com hiring.cafe njp.gov.pk ppsc.gop.pk fpsc.gov.pk brightspyre.com paperpk.com wa.me t.me'.split()
S=set(KEEP)
for h,r in pop.items():
    g=regdom(h)
    if r<=50000 and g not in FREE and bad[g]<4: S.add(g)
def fnv(s):
    h=2166136261
    for c in s.encode(): h=((h^c)*16777619)&0xffffffff
    return h
a=np.array(sorted({fnv(s) for s in S}),dtype='<u4');print(len(S),len(a))
open('/home/claude/jobscan/js/models/sites.js','w').write('window.JS_MODELS=window.JS_MODELS||{};window.JS_MODELS.sites="'+base64.b64encode(a.tobytes()).decode()+'";\n')
