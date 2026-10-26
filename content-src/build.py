#!/usr/bin/env python3
"""Builds cert-terminal-vXX/content/*.json from authored sources in content-src/."""
import json,sys,os

here=os.path.dirname(os.path.abspath(__file__))

def fail(message):
    raise ValueError(message)

def L(n):
    path=os.path.join(here,n)
    try:
        with open(path,encoding='utf8') as f:
            return json.load(f)
    except FileNotFoundError:
        fail(f'{n}: file not found')
    except json.JSONDecodeError as e:
        fail(f'{n}: invalid JSON at line {e.lineno}, column {e.colno}: {e.msg}')

def text(value,name,maximum=None):
    if not isinstance(value,str) or not value.strip():
        fail(f'{name}: must be a non-empty string')
    value=value.strip()
    if maximum is not None and len(value)>maximum:
        fail(f'{name}: must be at most {maximum} characters')
    return value

def validate_objectives(ob):
    if not isinstance(ob,dict):
        fail('security-plus-objectives.json: top level must be an object')
    text(ob.get('cert'),'objectives.cert')
    checked=text(ob.get('checked'),'objectives.checked')
    versions=ob.get('versions')
    if not isinstance(versions,dict) or not versions:
        fail('objectives.versions: must contain at least one exam version')
    for code,version in versions.items():
        text(code,f'objectives version code')
        if not isinstance(version,dict):
            fail(f'objectives.versions.{code}: must be an object')
        for key in ('label','status','source'):
            text(version.get(key),f'objectives.versions.{code}.{key}')
        if not version['source'].startswith('https://'):
            fail(f'objectives.versions.{code}.source: must use https://')
        domains=version.get('domains')
        if not isinstance(domains,list) or not domains:
            fail(f'objectives.versions.{code}.domains: must be a non-empty array')
        domain_ids=set()
        total=0
        for di,domain in enumerate(domains,1):
            prefix=f'objectives.versions.{code}.domains[{di}]'
            if not isinstance(domain,dict):
                fail(f'{prefix}: must be an object')
            did=text(domain.get('id'),f'{prefix}.id')
            short=text(domain.get('short'),f'{prefix}.short')
            text(domain.get('title'),f'{prefix}.title')
            if did in domain_ids:
                fail(f'{prefix}.id: duplicate domain id {did}')
            domain_ids.add(did)
            weight=domain.get('weight')
            if not isinstance(weight,(int,float)) or isinstance(weight,bool) or weight<=0:
                fail(f'{prefix}.weight: must be a positive number')
            total+=weight
            objectives=domain.get('objectives')
            if not isinstance(objectives,list):
                fail(f'{prefix}.objectives: must be an array')
            objective_ids=set()
            for oi,obj in enumerate(objectives,1):
                oprefix=f'{prefix}.objectives[{oi}]'
                if not isinstance(obj,dict):
                    fail(f'{oprefix}: must be an object')
                oid=text(obj.get('id'),f'{oprefix}.id')
                text(obj.get('title'),f'{oprefix}.title')
                if oid in objective_ids:
                    fail(f'{oprefix}.id: duplicate objective id {oid} in domain {short}')
                objective_ids.add(oid)
        if abs(total-100)>0.001:
            fail(f'objectives.versions.{code}.domains: weights must total 100 (got {total:g})')
    return checked,versions

def validate_questions(qp,versions,default_exam,label='questions'):
    if not isinstance(qp,dict) or not isinstance(qp.get('questions'),list):
        fail(f'{label}: must be an array')
    valid_objectives={}
    valid_domains={}
    domain_has_objectives={}
    for code,version in versions.items():
        valid_objectives[code]=set()
        valid_domains[code]=set()
        for domain in version['domains']:
            valid_domains[code].add(domain['short'])
            domain_has_objectives[(code,domain['short'])]=bool(domain['objectives'])
            valid_objectives[code].update(obj['id'] for obj in domain['objectives'])
    seen=set()
    for index,q in enumerate(qp['questions'],1):
        prefix=f'questions[{index}]'
        if not isinstance(q,dict):
            fail(f'{prefix}: must be an object')
        kind=text(q.get('type'),f'{prefix}.type')
        if kind!='mcq':
            fail(f'{prefix}.type: unsupported authored type {kind!r}; expected "mcq"')
        question=text(q.get('question'),f'{prefix}.question',500)
        options=q.get('options')
        if not isinstance(options,list) or len(options)!=4:
            fail(f'{prefix}.options: must contain exactly four options')
        clean_options=[text(option,f'{prefix}.options[{i}]',300) for i,option in enumerate(options)]
        if len({option.casefold() for option in clean_options})!=4:
            fail(f'{prefix}.options: options must be unique')
        correct=q.get('correctIndex')
        if not isinstance(correct,int) or isinstance(correct,bool) or not 0<=correct<4:
            fail(f'{prefix}.correctIndex: must be an integer from 0 to 3')
        text(q.get('explanation'),f'{prefix}.explanation',800)
        wrong=q.get('wrong')
        if not isinstance(wrong,list) or len(wrong)!=4:
            fail(f'{prefix}.wrong: must contain exactly four explanations')
        objective=q.get('objective')
        exams=q.get('exams')
        if exams is None:
            exams=[default_exam]
        if not isinstance(exams,list) or not exams or any(not isinstance(code,str) or code not in versions for code in exams):
            fail(f'{prefix}.exams: must list one or more known exam version codes')
        if len(set(exams))!=len(exams):
            fail(f'{prefix}.exams: contains duplicate exam version codes')
        overrides=q.get('map',{})
        if not isinstance(overrides,dict) or any(k not in exams for k in overrides):
            fail(f'{prefix}.map: must be an object keyed by exam version codes that the question lists in "exams"')
        for code in exams:
            # a question may use different domain/objective ids in different exam versions (V7 vs V8 numbering)
            eff=overrides.get(code,{})
            if not isinstance(eff,dict) or any(k not in ('domain','objective') for k in eff):
                fail(f'{prefix}.map.{code}: may only contain "domain" and "objective"')
            domain=eff.get('domain',q.get('domain'))
            objective=eff.get('objective',q.get('objective'))
            if domain not in valid_domains[code]:
                fail(f'{prefix}.domain: {domain!r} is not defined for {code}')
            if domain_has_objectives[(code,domain)]:
                text(objective,f'{prefix}.objective')
                if objective not in valid_objectives[code]:
                    fail(f'{prefix}.objective: {objective} is not defined for {code}')
            elif objective not in (None,''):
                fail(f'{prefix}.objective: {code} has no objective list for domain {domain}, so questions there must not set an objective')
        key=question.casefold()
        if key in seen:
            fail(f'{prefix}.question: duplicate question text')
        seen.add(key)
    return len(qp['questions'])

# One row per certificate. Security+ keeps its original file names; other certs live in content-src/<folder>/.
CERTS=[
 {'cert':'Security+','id':'security-plus','objectives':'security-plus-objectives.json','base':'security-plus-questions.json','qdir':'questions','default_exam':'SY0-801','rev':'2026-10-25.2',
  'review':'AI-written, fact-checked by AI, not expert-reviewed. Report anything wrong with the flag button.'},
 {'cert':'CCNA','id':'ccna','objectives':'ccna/objectives.json','base':None,'qdir':'ccna/questions','default_exam':'200-301','rev':'2026-10-25.1',
  'review':"AI-written, not expert-reviewed. Check against Cisco's current exam topics and report anything wrong with the flag button."},
 {'cert':'AWS CCP','id':'aws-ccp','objectives':'aws-ccp/objectives.json','base':None,'qdir':'aws-ccp/questions','default_exam':'CLF-C02','rev':'2026-10-25.1',
  'review':'AI-written, not expert-reviewed. AWS services change often: check against the current exam guide and report anything wrong with the flag button.'},
 {'cert':'Linux+','id':'linux-plus','objectives':'linux-plus/objectives.json','base':None,'qdir':'linux-plus/questions','default_exam':'XK0-006','rev':'2026-10-25.1',
  'review':'AI-written, not expert-reviewed. Domain-level only: the numbered XK0-006 objective list is not loaded. Report anything wrong with the flag button.'},
]

def build_cert(c,out):
    ob=L(c['objectives'])
    checked,versions=validate_objectives(ob)
    if c['default_exam'] not in versions:
        fail(f"{c['objectives']}: default exam {c['default_exam']} is not one of its versions")
    questions=[]
    if c['base']:
        base=L(c['base'])
        if not isinstance(base,dict) or not isinstance(base.get('questions'),list):
            fail(f"{c['base']}.questions: must be an array")
        questions+=base['questions']
    qdir=os.path.join(here,c['qdir'])
    if os.path.isdir(qdir):
        for fname in sorted(os.listdir(qdir)):
            if fname.endswith('.json'):
                batch=L(os.path.join(c['qdir'],fname))
                if not isinstance(batch,dict) or not isinstance(batch.get('questions'),list):
                    fail(f"{c['qdir']}/{fname}: top level must be an object with a \"questions\" array")
                questions+=batch['questions']
    qp={'questions':questions}
    count=validate_questions(qp,versions,c['default_exam'],label=f"{c['cert']} questions")
    exams={}
    for code,v in versions.items():
        exams[code]={"label":v['label'],"status":v['status'],"source":v['source'],"checked":checked,"domains":[{"id":d['id'],"short":d['short'],"title":d['title'],"weight":d['weight'],"objectives":d['objectives']} for d in v['domains']]}
    qs=[]
    for q in questions:
        q=dict(q)
        if not q.get('exams'):
            q['exams']=[c['default_exam']]
        qs.append(q)
    content={"format":"cert-terminal-content","id":c['id'],"cert":c['cert'],"rev":c['rev'],"checked":checked,"review":c['review'],"exams":exams,"questions":qs}
    with open(os.path.join(out,'content',c['id']+'.json'),'w',encoding='utf8') as f:
        json.dump(content,f,ensure_ascii=False,separators=(',',':'))
    longest=sum(1 for q in qs if len(q['options'][q['correctIndex']])>=max(len(o) for o in q['options']))
    print(f"{c['cert']}: validated {count} questions across {len(versions)} exam version(s)")
    if qs and longest/len(qs)>0.45:
        print(f"warning: {c['cert']}: the correct option is the longest in {100*longest//len(qs)}% of questions (a test-taking tell); aim for under 45%",file=sys.stderr)

if len(sys.argv)!=2:
    print(f'Usage: {os.path.basename(sys.argv[0])} <bundle folder>',file=sys.stderr)
    sys.exit(2)

out=os.path.abspath(sys.argv[1])
os.makedirs(os.path.join(out,'content'),exist_ok=True)
built=[]
for c in CERTS:
    if os.path.exists(os.path.join(here,c['objectives'])):   # a cert with no source yet is skipped, not an error
        build_cert(c,out)
        built.append(c['id']+'.json')
with open(os.path.join(out,'content','manifest.json'),'w') as f:
    json.dump({"v":1,"files":built},f)
