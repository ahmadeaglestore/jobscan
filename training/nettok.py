from feats_text import clean,WORD
from roman import translate
def nettok(t):
    return translate([w if w[0]!='!' else '!!' for w in WORD.findall(clean(t)) if len(w)<25])[:400]
