"""Authoring helpers. Q(domain, objective, question, correct, [(wrong, reason)x3], why, ref=None, exams=None)"""
import re,json
ALL=[]
DOMS={"Concepts","Threats","Architecture","Operations","Governance"}
def Q(dom,obj,question,correct,wrongs,why,ref=None,exams=None):
    assert len(wrongs)==3,question
    ALL.append(dict(dom=dom,obj=obj,q=question,c=correct,w=wrongs,why=why,ref=ref,exams=exams))
def norm(s):return set(re.findall(r'[a-z0-9]+',s.lower()))
def build(track="Security+",domains=DOMS,seed=0):
    out=[];errs=[]
    for i,x in enumerate(ALL):
        t=(i+seed)%4
        opts=[None]*4;wr=['']*4
        opts[t]=x['c']
        slots=[j for j in range(4) if j!=t]
        for s,(wt,wreason) in zip(slots,x['w']):
            opts[s]=wt;wr[s]=wreason
        d={"type":"mcq","domain":x['dom'],"objective":x['obj'],"question":x['q'],"options":opts,"correctIndex":t,"explanation":x['why'],"wrong":wr}
        if x['ref']:d['ref']=x['ref']
        if x['exams']:d['exams']=x['exams']
        # validation
        if x['dom'] not in domains:errs.append((i,'domain',x['dom']))
        if not 10<=len(x['q'])<=900:errs.append((i,'qlen'))
        if len({o.lower() for o in opts})!=4 or any(not o or len(o)>300 for o in opts):errs.append((i,'opts',x['q'][:50]))
        if len(x['why'])>800 or not x['why']:errs.append((i,'why'))
        if any(not r or len(r)>400 for j,r in enumerate(wr) if j!=t):errs.append((i,'wrong reason',x['q'][:50]))
        # option length giveaway: correct strictly the longest by a wide margin
        L=[len(o) for o in opts]
        if L[t]==max(L) and L[t]>1.8*sorted(L)[-2] and L[t]>40:errs.append((i,'giveaway length',x['q'][:50]))
        out.append(d)
    # near-duplicate check
    ns=[norm(re.sub(r'```.*?```','',x['q'],flags=re.S)) for x in ALL]   # exhibits are shared between questions on purpose: compare the prose only
    for a in range(len(ns)):
        for b in range(a+1,len(ns)):
            j=len(ns[a]&ns[b])/max(1,len(ns[a]|ns[b]))
            if j>0.7:errs.append((a,b,'near-duplicate',round(j,2)))
    return out,errs
