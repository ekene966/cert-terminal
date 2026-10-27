#!/usr/bin/env python3
"""Usage: build.py <bundle-folder> [slug ...]
Each cert lives in content-src/<slug>/ with objectives.json, optional sample.json (pre-built questions),
and c*.py modules that call qlib.Q(...). Writes <bundle>/content/<slug>.json and manifest.json."""
import sys,os,json,glob,importlib
here=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,here)
import qlib
def build_one(slug,out):
    d=os.path.join(here,slug);qlib.ALL.clear()
    sys.path.insert(0,d)
    for k in [k for k in sys.modules if k.startswith('c') and k[1:2].isdigit()]:del sys.modules[k]
    for f in sorted(glob.glob(os.path.join(d,'c*.py'))):importlib.import_module(os.path.basename(f)[:-3])
    sys.path.remove(d)
    ob=json.load(open(os.path.join(d,'objectives.json'),encoding='utf8'))
    domains={x['short'] for v in ob['versions'].values() for x in v['domains']}
    sample=json.load(open(os.path.join(d,'sample.json'),encoding='utf8'))['questions'] if os.path.exists(os.path.join(d,'sample.json')) else []
    qs,errs=qlib.build(domains=domains)
    # duplicates against the sample
    sn=[qlib.norm(x['question']) for x in sample]
    for i,x in enumerate(qlib.ALL):
        n=qlib.norm(x['q'])
        for k,m in enumerate(sn):
            if len(n&m)/max(1,len(n|m))>0.6:errs.append((i,'dup of sample',k))
    # every objective id must exist in at least one exam version
    valid={o['id'] for v in ob['versions'].values() for dm in v['domains'] for o in dm['objectives']}
    for q in qs+sample:
        if valid and q['objective'] not in valid:errs.append((q['question'][:40],'unknown objective',q['objective']))
    if errs:
        print(slug,'ERRORS',errs);return None
    exams={}
    for code,v in ob['versions'].items():
        exams[code]={"label":v['label'],"status":v['status'],"source":v['source'],"checked":ob['checked'],"domains":[{"id":x['id'],"short":x['short'],"title":x['title'],"weight":x['weight'],"objectives":x['objectives']} for x in v['domains']]}
    allq=[]
    for q in sample+qs:
        q=dict(q)
        for k in list(q):
            if q[k] is None:del q[k]
        allq.append(q)
    for q in allq:
        for rule in ob.get('exam_rules',[]):
            if q.get('objective') in rule['objectives']:q['exams']=rule['exams']
    content={"format":"cert-terminal-content","id":slug,"cert":ob['cert'],"rev":ob['rev'],"checked":ob['checked'],"review":ob['review'],"exams":exams,"questions":allq}
    json.dump(content,open(os.path.join(out,'content',slug+'.json'),'w'),ensure_ascii=False,separators=(',',':'))
    from collections import Counter
    print(slug,len(allq),'questions',dict(Counter(q['domain'] for q in allq)));return {"file":slug+'.json',"cert":ob['cert'],"title":ob.get('title',ob['cert']),"q":len(allq),"core":slug in CORE}
CORE={'security-plus','ccna','aws-ccp','linux-plus','cissp'}
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out+'/content',exist_ok=True)
    slugs=sys.argv[2:] or sorted(x for x in os.listdir(here) if os.path.isdir(os.path.join(here,x)) and os.path.exists(os.path.join(here,x,'objectives.json')))
    files=[f for f in (build_one(s,out) for s in slugs) if f]
    mp=out+'/content/manifest.json';old={}
    if os.path.exists(mp):  # partial builds merge instead of overwriting
        try:old={e['file']:e for e in json.load(open(mp))['files'] if isinstance(e,dict)}
        except Exception:old={}
    for e in files:old[e['file']]=e
    json.dump({"v":2,"files":[old[k] for k in sorted(old)]},open(mp,'w'),separators=(',',':'))
    sys.exit(0 if len(files)==len(slugs) else 1)
