#!/usr/bin/env python3
"""Builds one self-contained index.html from index.html + css/ + js/ (used by the test suite).
Usage: single.py <bundle> <outdir>   -> <outdir>/index.html and <outdir>/content symlink"""
import re,sys,os
b,o=sys.argv[1],sys.argv[2];h=open(b+'/index.html',encoding='utf8').read()
h=re.sub(r'<link rel="stylesheet" href="(css/[^"]+)">',lambda m:'<style>\n'+open(b+'/'+m.group(1),encoding='utf8').read()+'</style>',h)
js=[open(b+'/'+f,encoding='utf8').read() for f in re.findall(r'<script src="(js/[^"]+)"></script>',h)]
h=re.sub(r'(<script src="js/[^"]+"></script>\n?)+',lambda m:'<script>\n'+'\n'.join(js)+'</script>\n',h,count=1)
os.makedirs(o,exist_ok=True);open(o+'/index.html','w',encoding='utf8').write(h)
for n in ('content','icon-192.png','icon-512.png','manifest.webmanifest'):
    t=o+'/'+n
    if os.path.lexists(t):os.remove(t)
    os.symlink(os.path.abspath(b+'/'+n),t)
