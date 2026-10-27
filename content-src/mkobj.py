"""Generate objectives.json from a compact spec. Usage: python3 mkobj.py <slug> <spec.py>
spec.py defines CERT, CODE, LABEL, STATUS, SOURCE, REVIEW(optional), DOMAINS=[(id,short,title,weight,[(objid,title),...]),...]"""
import sys,json,os
slug,spec=sys.argv[1:3];g={};exec(open(spec).read(),g)
rev='2026-10-27.1'
d={"cert":g['CERT'],"checked":"2026-10-27","rev":rev,"review":g.get('REVIEW',"AI-written, AI-audited, not expert-reviewed. Domains and weights match the vendor's published exam page; objective numbering follows the public objective structure and is not checked against the PDF."),
 "versions":{g['CODE']:{"label":g['LABEL'],"status":g['STATUS'],"source":g['SOURCE'],"domains":[{"id":i,"short":s,"title":t,"weight":w,"objectives":[{"id":a,"title":b} for a,b in o]} for i,s,t,w,o in g['DOMAINS']]}}}
os.makedirs(slug,exist_ok=True);json.dump(d,open(os.path.join(slug,'objectives.json'),'w'),indent=1)
print(slug,sum(x[3] for x in g['DOMAINS']))
