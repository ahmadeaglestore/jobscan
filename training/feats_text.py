"""Cleans text and cuts it into features. The SAME steps are repeated in jobscan/js/engine.js."""
import re,unicodedata
SHORT=r'(?:bit\.ly|tinyurl\.com|cutt\.ly|t\.co|is\.gd|rb\.gy|shorturl\.at|goo\.gl|ow\.ly|rebrand\.ly|s\.id|tiny\.cc)'
TLD=r'(?:com|net|org|pk|co|io|top|xyz|online|site|info|biz|click|shop|live|vip|club|link|app|me|uk|in|us|ly|gd|gl|de|ca|au|gov|edu|work|store|website|space|icu|cc|ru|cn)'
HOM=str.maketrans('аеорсухіјѕԁοаν','aeopcyxijsdoav')
CUR=r'(?:rs|pkr|inr|usd|aed|gbp|eur|aud|cad|sar|myr|ngn|rupees?|rupay|rupaye|rupiya|dollars?|pounds?|euros?|dirhams?|riyals?|peso|usdt|bucks)'
RX=[(re.compile(p,re.A),r) for p,r in [
 (r'#email_\w+#|[\w.+-]+@(?:gmail|yahoo|hotmail|outlook|live|aol|ymail|protonmail|mail|icloud)\.[a-z.]+',' xfreemail xemail '),
 (r'[\w.+-]+@[\w-]+\.[a-z][a-z.]+',' xemail '),
 (r'#url_\w+#',' xurl '),(r'#phone_\w+#',' xphone '),
 (r'(?:https?:?\s*/{1,2}\s*)?(?:api\.)?\bwa\s?\.\s?me\b\s?/?\s?\S*|chat\.whatsapp\.com/\S+',' whatsapp xchat '),
 (r'(?:https?:?\s*/{1,2}\s*)?\bt\.me/\S*',' telegram xchat '),
 (r'(?:https?:?\s*/{1,2}\s*)?'+SHORT+r'(?:/\S*)?',' xshort xurl '),
 (r'https?:?\s*/{1,2}\s*\S+|www\.\S+|\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.'+TLD+r'\b(?:/\S*)?',' xurl '),
 (r'(?<!\S)@[a-z]\w{3,}',' xhandle '),
 (r'(?:\brs\.?|\bpkr\.?|\binr\.?|\busd|\baed|\baud|[$£€₹])\s?\d[\d,.]*\d?(?:\s?(?:k|lakhs?|lacs?|crores?|hazar|m)\b)?(?:\s?/-)?',' xmoney '),
 (r'\b\d[\d,.]*\s?(?:k|lakhs?|lacs?|crores?|hazar)?\s?(?:'+CUR+r'\b|/-|[$£€₹])',' xmoney '),
 (r'\b\d[\d,.]*\s?(?:lakhs?|lacs?|crores?|hazar)\b',' xmoney '),
 (r'\+?\d[\d\s()-]{8,}\d',' xphone '),
 (r'\d+(?:[.,]\d+)*\s?%',' xpercent '),
 (r'\d+(?:[.,:]\d+)*',' xnum '),
]]
BE={'is':'be','are':'be','am':'be','was':'be','were':'be','been':'be','being':'be','im':'i be','youre':'you be','were':'be','has':'have','had':'have','does':'do','did':'do','done':'do','pls':'please','plz':'please','u':'you','ur':'your','r':'be','youve':'you have','thats':'that be','its':'it be','whats':'what be','ive':'i have','made':'make','paid':'pay','sent':'send','won':'win','got':'get','gave':'give','bought':'buy','sold':'sell','earned':'earn','chosen':'choose','an':'a'}
def stem(w):
    if w in BE: return BE[w]
    if len(w)<5 or w[0]=='x': return w[:-1] if len(w)==4 and w[-1]=='s' and w[-2] not in 'sui' else w
    if w.endswith('ies'): return w[:-3]+'y'
    if w.endswith('sses'): return w[:-2]
    for s in('ing','ed'):
        if w.endswith(s) and len(w)-len(s)>=3 and re.search('[aeiouy]',w[:-len(s)]):
            w=w[:-len(s)]
            if len(w)>3 and w[-1]==w[-2] and w[-1] not in 'lsz': w=w[:-1]
            break
    else:
        if w[-1]=='s' and w[-2] not in 'su': w=w[:-1]
    if len(w)>4 and w[-1]=='e': w=w[:-1]
    return w
def clean(t):
    t=unicodedata.normalize('NFKC',str(t)); t=re.sub('[\u200b-\u200f\ufeff\u00ad]','',t)
    t=re.sub(r'\bX{1,}\b|X{2,}',lambda m:'9'*len(m.group()),t); t=t.lower().translate(HOM)
    t=t.replace('&amp;','&').replace('&nbsp;',' ').replace('&lt;','<').replace('&gt;','>')
    for a,b in RX: t=a.sub(b,t)
    t=re.sub(r"\b([a-z]+) ?n[’'` ]?t\b",r'\1nt',t) if "'" in t or '’' in t else t
    t=re.sub("[’'`]",'',t); return t
WORD=re.compile(r'[^\W\d_]+|!!+')
def words(t):
    o=[]
    for w in WORD.findall(clean(t)):
        if w[0]=='!': o.append('!!');continue
        if len(w)>24: continue
        o+=stem(w).split(' ')
    return o
def tok_words(ws):
    T=list(ws)+[a+' '+b for a,b in zip(ws,ws[1:])]
    return T
def tok_chars(ws):
    o=[]
    for w in ws:
        if w[0]=='x' and w in SPECIAL: continue
        s='<'+w+'>'
        for n in(3,4,5):
            for i in range(len(s)-n+1): o.append('~'+s[i:i+n])
    return o
SPECIAL={'xfreemail','xemail','xurl','xphone','xchat','xshort','xhandle','xmoney','xpercent','xnum'}
