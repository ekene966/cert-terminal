"""python3 shorten.py file.py : reads PAIRS from stdin as lines 'old => new' (correct answer text swap)."""
import sys
s=open(sys.argv[1]).read();miss=0
for ln in sys.stdin.read().splitlines():
    if ' => ' not in ln:continue
    a,b=ln.split(' => ',1);k='"'+a+'"'
    if s.count(k)!=1:print('COUNT',s.count(k),a[:50]);miss+=1;continue
    s=s.replace(k,'"'+b+'"')
open(sys.argv[1],'w').write(s);print('ok miss',miss)
