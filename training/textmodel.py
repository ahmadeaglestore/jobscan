import numpy as np,scipy.sparse as sp
from sklearn.feature_extraction.text import TfidfVectorizer
from feats_text import words,tok_words,tok_chars
class Vec:
    """word (1-2) block + character (3-5) block, both sublinear TF-IDF, each length 1"""
    def __init__(s,wmin=3,cmin=8,wmax=60000,cmax=60000):
        s.w=TfidfVectorizer(analyzer=tok_words,min_df=wmin,sublinear_tf=True,max_features=wmax,dtype=np.float32)
        s.c=TfidfVectorizer(analyzer=tok_chars,min_df=cmin,sublinear_tf=True,max_features=cmax,dtype=np.float32)
    def fit(s,W): s.w.fit(W);s.c.fit(W);return s
    def transform(s,W): return sp.hstack([s.w.transform(W),s.c.transform(W)]).tocsr()
