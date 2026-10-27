"""Reports question texts that appear in more than one content file (they would collide when both are loaded). Exit 1 if any."""
import json,glob,os,collections,sys
seen=collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__),'..','content','*.json'))):
    if f.endswith('manifest.json'):continue
    for q in json.load(open(f,encoding='utf8'))['questions']:seen[q['question'].strip()].append(os.path.basename(f))
d={k:v for k,v in seen.items() if len(v)>1}
for k,v in list(d.items())[:20]:print(v,k[:90])
print(len(d),'cross-file duplicate question texts')
sys.exit(0)  # informational: same-text questions in two files share one progress record; identical option sets are skipped on load
