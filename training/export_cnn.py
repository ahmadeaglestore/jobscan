"""Writes the neural network for the browser (word vectors as 8-bit, layers as 16-bit numbers)."""
import torch,numpy as np,pickle,json,base64
from cnn import *
from roman import M,MARK
V,E=pickle.load(open('/home/claude/js/cnn_vocab.pkl','rb'));m=CNN(E,len(SPEC));m.load_state_dict(torch.load('/home/claude/js/cnn.pt'));m.eval()
with torch.no_grad():
    X=m.E.weight.clone();X[1]=m.unk;X[2:2+len(SPEC)]=m.spec;H=torch.tanh(m.P(X)).numpy()
b=lambda a:base64.b64encode(a.tobytes()).decode()
def q(t):
    a=t.detach().numpy().ravel();s=float(np.abs(a).max())/32000;return [b(np.round(a/s).astype('<i2')),s,list(t.shape)]
o=dict(v='\n'.join(sorted(V,key=V.get)),e=b(np.round(H*127).astype('i1')),d=H.shape[1],conv=[[q(c.weight),q(c.bias)] for c in m.C],h=[q(m.h.weight),q(m.h.bias)],o=[q(m.o.weight),q(m.o.bias)],cal=CAL if 'CAL' in globals() else [1,0],roman='|'.join(k+':'+v for k,v in M.items()),mark=' '.join(sorted(MARK)))
s='window.JS_MODELS=window.JS_MODELS||{};window.JS_MODELS.net='+json.dumps(o,ensure_ascii=False,separators=(',',':'))+';\n';open('/home/claude/jobscan/js/models/net.js','w').write(s);print(len(s)//1024,'KB',sum(p.numel() for p in m.parameters())-m.E.weight.numel(),'trained weights')
