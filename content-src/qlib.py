"""Authoring helpers. Q(domain, objective, question, correct, [(wrong, reason)x3], why, ref=None, exams=None)"""
import re,json
ALL=[]
DOMS={"Concepts","Threats","Architecture","Operations","Governance"}
def Q(dom,obj,question,correct,wrongs,why,ref=None,exams=None,grp=None):
    assert len(wrongs)==3,question
    ALL.append(dict(dom=dom,obj=obj,q=question,c=correct,w=wrongs,why=why,ref=ref,exams=exams,grp=grp))
def M(dom,obj,question,corrects,wrongs,why,ref=None,exams=None):
    """Multi-select ('Select TWO/THREE'): corrects=[text,..] (2 or 3), wrongs=[(text,reason),..] so that 5 or 6 options in total. Scored exact-match."""
    assert 2<=len(corrects)<=3 and 5<=len(corrects)+len(wrongs)<=6,question
    ALL.append(dict(dom=dom,obj=obj,q=question,c=corrects[0],cs=list(corrects),w=wrongs,why=why,ref=ref,exams=exams,grp=None))
import random,hashlib
_GN=[0]
def Facts(dom,obj,pairs,fwd,back=None,why="{a}: {b}.",rsn="{ob} belongs to {oa}, not to {a}.",rsn_back="{oa} goes with {ob}, not with {b}.",ref=None,exams=None,pool=None):
    """Fact-table questions. pairs=[(a,b),...]; fwd uses {a} (answer b); back uses {b} (answer a).
    Distractors come from the same table (pool=extra pairs allowed), chosen to be close in length to the answer.
    Each call/direction is one template group: siblings are exempt from the near-duplicate check, but every a must be unique."""
    allp=list(pairs)+list(pool or [])
    assert len({a for a,b in pairs})==len(pairs),'duplicate key in Facts '+fwd[:40]
    def mk(stem,key,ans,other,r):
        rng=random.Random(hashlib.md5((stem+key).encode()).hexdigest())
        cands=[p for p in allp if p[other]!=p[ans] and p[ans]!=p[1-ans] and p[other].strip().lower()!=p[ans].strip().lower()]
        return rng,cands
    if back:assert len({b for a,b in pairs})==len(pairs),'duplicate value in Facts with back '+back[:40]
    for direction,stem in (('f',fwd),('b',back)):
        if not stem:continue
        _GN[0]+=1;g='fact%d'%_GN[0]
        for a,b in pairs:
            q,c,rs=(stem.format(a=a),b,rsn) if direction=='f' else (stem.format(b=b),a,rsn_back)
            idx=1 if direction=='f' else 0          # index of the answer inside a pair
            rng=random.Random(hashlib.md5((stem+a+b).encode()).hexdigest())
            seen={c.strip().lower()};cands=[]
            for p in allp:
                v=p[idx]
                if v.strip().lower() in seen:continue
                # skip a distractor whose partner equals ours (same concept)
                if p[1-idx].strip().lower()==(a if direction=='f' else b).strip().lower():continue
                seen.add(v.strip().lower());cands.append(p)
            assert len(cands)>=3,('too few distractors',q)
            rng.shuffle(cands);cands.sort(key=lambda p:abs(len(p[idx])-len(c)))
            pick=cands[:6];rng.shuffle(pick);pick=pick[:3]
            wrongs=[(p[idx],rs.format(a=a,b=b,oa=p[0],ob=p[1])) if direction=='f' else (p[idx],rs.format(a=a,b=b,oa=p[0],ob=p[1])) for p in pick]
            ALL.append(dict(dom=dom,obj=obj,q=q,c=c,w=wrongs,why=why.format(a=a,b=b),ref=ref,exams=exams,grp=g))
def norm(s):return set(re.findall(r'[a-z0-9]+',s.lower()))
def enrich_reason(r,why):
    """A wrong-answer note shorter than 22 characters ('Not related.') teaches nothing: keep it and add the explanation of the right answer."""
    r=(r or '').strip()
    if len(r)>=22:return r
    w=(why or '').strip()
    if len(w)>300:w=w[:297].rstrip()+'...'
    return (r.rstrip('.')+'. ' if r else '')+'Not the answer here: '+w
def build(track="Security+",domains=DOMS,seed=0):
    out=[];errs=[]
    for i,x in enumerate(ALL):
        multi=bool(x.get('cs'))
        if multi:
            n=len(x['cs'])+len(x['w']);rng=random.Random(hashlib.md5(x['q'].encode()).hexdigest())
            cpos=sorted(rng.sample(range(n),len(x['cs'])));t=cpos[0]
            opts=[None]*n;wr=['']*n
            for pz,ct in zip(cpos,x['cs']):opts[pz]=ct
            for sl,(wt,wreason) in zip([j for j in range(n) if j not in cpos],x['w']):opts[sl]=wt;wr[sl]=enrich_reason(wreason,x['why'])
        else:
            t=(i+seed)%4
            opts=[None]*4;wr=['']*4
            opts[t]=x['c']
            slots=[j for j in range(4) if j!=t]
            for s,(wt,wreason) in zip(slots,x['w']):
                opts[s]=wt;wr[s]=enrich_reason(wreason,x['why'])
        d={"type":"mcq","domain":x['dom'],"objective":x['obj'],"question":x['q'],"options":opts,"correctIndex":t,"explanation":x['why'],"wrong":wr}
        if multi:d['correctIndexes']=cpos
        if x['ref']:d['ref']=x['ref']
        if x['exams']:d['exams']=x['exams']
        # validation
        if x['dom'] not in domains:errs.append((i,'domain',x['dom']))
        if not 10<=len(x['q'])<=900:errs.append((i,'qlen'))
        if len({o.lower() for o in opts})!=len(opts) or any(not o or len(o)>300 for o in opts):errs.append((i,'opts',x['q'][:50]))
        if len(x['why'])>800 or not x['why']:errs.append((i,'why'))
        if any(not r or len(r)>400 for j,r in enumerate(wr) if j not in (cpos if multi else [t])):errs.append((i,'wrong reason',x['q'][:50]))
        # option length giveaway: correct strictly the longest by a wide margin
        L=[len(o) for o in opts]
        if not multi and L[t]==max(L) and L[t]>1.8*sorted(L)[-2] and L[t]>40:errs.append((i,'giveaway length',x['q'][:50]))
        if multi and not re.search(r'select (two|three)',x['q'],re.I):errs.append((i,'multi stem must say Select TWO/THREE',x['q'][:50]))
        out.append(d)
    # near-duplicate check
    ns=[norm(re.sub(r'```.*?```','',x['q'],flags=re.S)) for x in ALL]   # exhibits are shared between questions on purpose: compare the prose only
    for a in range(len(ns)):
        for b in range(a+1,len(ns)):
            if ALL[a].get('grp') and ALL[a].get('grp')==ALL[b].get('grp'):continue   # same fact-table template: answers differ by design
            j=len(ns[a]&ns[b])/max(1,len(ns[a]|ns[b]))
            if j>0.7:errs.append((a,b,'near-duplicate',round(j,2)))
    return out,errs
