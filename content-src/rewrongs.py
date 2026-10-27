"""Usage: python3 rewrongs.py <file.py> <fixes.py>  -- fixes.py defines FIX={correct_string:[(wrong,reason)x3]}.
Replaces the wrong-answer list of the Q whose correct answer string matches (optionally also replaces the correct answer: key may be (old,new))."""
import sys,re,importlib.util
spec=importlib.util.spec_from_file_location('fx',sys.argv[2]);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
s=open(sys.argv[1]).read();miss=0
def lit(x):return '"'+x.replace('\\','\\\\').replace('"','\\"')+'"'
for k,w in m.FIX.items():
    old,new=(k if isinstance(k,tuple) else (k,k))
    pat=re.compile(r'( )('+re.escape(lit(old))+r'),\[\(.*?\)\],\n',re.S)
    mt=pat.search(s)
    if not mt:print('NOT FOUND',old[:60]);miss+=1;continue
    rep=' '+lit(new)+',['+','.join('('+lit(a)+','+lit(b)+')' for a,b in w)+'],\n'
    s=s[:mt.start()]+rep+s[mt.end():]
open(sys.argv[1],'w').write(s);print('done, missing',miss)
