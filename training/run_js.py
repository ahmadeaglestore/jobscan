import json,subprocess
def run(code,data):
    json.dump(data,open('/tmp/in.json','w'));D='/home/claude/jobscan/js/'
    js="const fs=require('fs');globalThis.window=globalThis;for(const f of['models/msg.js','models/net.js','models/job.js','models/url.js','models/sites.js','engine.js','check.js'])(0,eval)(fs.readFileSync('"+D+"'+f,'utf8'));const IN=JSON.parse(fs.readFileSync('/tmp/in.json'));"+code
    open('/tmp/run.js','w').write(js);r=subprocess.run(['node','/tmp/run.js'],capture_output=True,text=True);assert not r.returncode,r.stderr;return json.loads(r.stdout)
