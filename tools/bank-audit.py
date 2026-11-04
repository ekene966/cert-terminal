#!/usr/bin/env python3
"""Classify every built question by style so gaps vs the real exam format are measured, not guessed.
Heuristic, not a quality judgement. Usage: python3 tools/bank-audit.py [--md audit/BANK-STYLE.md]"""
import json,glob,re,sys,os,collections
TPL=re.compile(r"(is described as:|^(in|for|within) [^,]{3,60}, what (is|does) '|, what does '.*' mean\?|^which term (from|in) .* is described as)",re.I)
DEF=re.compile(r"(is described as|which (term|port|protocol|acronym)\b|what does .* stand for|stands for|which of the following (best )?(describes|defines)|is defined as|goes with|matches? (the )?(description|definition))",re.I)
SCEN=re.compile(r"\b(a|an|the)\s+(company|organi[sz]ation|administrator|technician|analyst|engineer|developer|manager|user|employee|customer|team|network|server|firewall|auditor|architect|ciso|help ?desk|small business|startup|bank|hospital)\b|\b(users? (report|complain|cannot|can't)|during|after|while|has (been|noticed|discovered)|is (investigating|reviewing|configuring|planning|deploying)|notices?|receives?|discovers?)\b",re.I)
QUAL=re.compile(r"\b(best|first|most likely|most appropriate|primary|next step|least|most effective|most cost[- ]effective|should)\b",re.I)
def cls(q):
    s=q['question'];n=len(s)
    exhibit='```' in s
    caps=re.search(r'\b(BEST|FIRST|MOST|LEAST|NEXT|PRIMARY)\b',s)
    scen=exhibit or (n>=150 and SCEN.search(s)) or n>=260 or (n>=100 and SCEN.search(s) and (QUAL.search(s) or caps)) or (caps and SCEN.search(s))
    if exhibit: return 'exhibit'
    if TPL.search(s): return 'template'
    if scen and (QUAL.search(s) or caps): return 'scenario+qualifier'
    if scen: return 'scenario'
    if DEF.search(s) or n<90: return 'recall'
    return 'other'
rows={};core={'security-plus','ccna','aws-ccp','linux-plus','cissp'}
for f in sorted(glob.glob('content/*.json')):
    if f.endswith('manifest.json'):continue
    slug=os.path.basename(f)[:-5];c=collections.Counter();L=[]
    for q in json.load(open(f))['questions']:c[cls(q)]+=1;L.append(len(q['question']))
    t=sum(c.values());rows[slug]=(t,c,sum(L)//max(1,len(L)))
out=['| cert | questions | scenario+qualifier | scenario | exhibit | template | recall | other | scenario share | avg stem chars |','|---|---|---|---|---|---|---|---|---|---|']
for slug,(t,c,a) in sorted(rows.items(),key=lambda x:(x[0] not in core,x[0])):
    sc=c['scenario+qualifier']+c['scenario']+c['exhibit']
    out.append(f"| {slug}{' *' if slug in core else ''} | {t} | {c['scenario+qualifier']} | {c['scenario']} | {c['exhibit']} | {c['template']} | {c['recall']} | {c['other']} | {100*sc/t:.1f}% | {a} |")
MULTI=sum(1 for f in glob.glob('content/*.json') if not f.endswith('manifest.json') for q in json.load(open(f))['questions'] if q.get('correctIndexes'))
T=sum(r[0] for r in rows.values());S=sum(r[1]['scenario+qualifier']+r[1]['scenario']+r[1]['exhibit'] for r in rows.values())
out.append(f"| **all** | {T} | | | | | | | {100*S/T:.1f}% | |")
out.append(f"\nMulti-select items (choose TWO/THREE): {MULTI}")
txt='\n'.join(out);print(txt)
if '--md' in sys.argv:
    p=sys.argv[sys.argv.index('--md')+1]
    open(p,'w').write("# Bank style audit\n\nHeuristic classification (tools/bank-audit.py). `*` = core cert. Questions are multiple choice (`mcq`); a few are choose-TWO/THREE (see the count below). Ordering and fill-in do not exist yet.\n\n"+txt+"\n")
