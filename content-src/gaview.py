import sys,importlib,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import qlib
d=sys.argv[1];sys.path.insert(0,d)
for f in sorted(glob.glob(d+'/c*.py')):importlib.import_module(os.path.basename(f)[:-3])
for i,x in enumerate(qlib.ALL):
    L=[len(x['c'])]+[len(w[0]) for w in x['w']]
    if L[0]==max(L) and L[0]>1.8*sorted(L)[-2] and L[0]>40:print(i,L,'|',x['c'])
