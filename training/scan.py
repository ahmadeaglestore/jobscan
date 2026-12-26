import re
def sentences(t):
    """splits text into sentences / lines; long runs are cut so every piece is 25-260 characters"""
    t=re.sub(r'(?<=[a-z])\.(?=[A-Z][a-z])','. ',str(t));o=[]
    for s in re.split(r'(?<=[.!?])\s+|\n+|\s*[•·▪●]\s*',t):
        s=s.strip(' -*\t')
        while len(s)>260:
            k=s.rfind(' ',120,260);k=k if k>0 else 260;o.append(s[:k]);s=s[k:].strip()
        if not s: continue
        if o and (len(s)<25 or len(o[-1])<25) and len(o[-1])+len(s)<260: o[-1]+=' '+s
        else: o.append(s)
    return o
