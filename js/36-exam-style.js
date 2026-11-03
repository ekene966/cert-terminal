'use strict';
/* 36-exam-style: "Scenario practice" drills only the situation-plus-qualifier questions that real exams lean on
   (a short recall question tests a term; these test a decision). Built-in bank only; same step format and mastery as other drills. */
const SCN_CUE=/\b(a|an|the)\s+(company|organi[sz]ation|administrator|technician|analyst|engineer|developer|manager|user|employee|customer|team|network|server|firewall|auditor|architect|help ?desk|router|switch|laptop)\b|\b(users? (report|complain)|has (been|noticed|discovered)|is (investigating|reviewing|configuring|planning|deploying))\b/i;
const SCN_CAPS=/\b(BEST|FIRST|MOST|LEAST|NEXT|PRIMARY)\b/;
const SCN_QUAL=/\b(best|first|most likely|most appropriate|next step|primary)\b/i;
/* shortcut: a heuristic on stem wording, not a human label; tools/bank-audit.py uses the same idea. Upgrade to an explicit tag in content-src if it misfires. */
function isScenarioQ(m){const s=String(m&&m.q||'');return s.indexOf('```')>=0||s.length>=250||(s.length>=100&&SCN_CUE.test(s)&&SCN_QUAL.test(s))||(SCN_CAPS.test(s)&&SCN_CUE.test(s))}
Object.assign(app,{
  scnQs(fid){return this.contentQs(fid).filter(isScenarioQ)},
  scnBtn(fid){const n=this.scnQs(fid).length;return n?`<button class="btn" data-click="app.scnStart('${esc(fid)}')">Scenario practice (${n})</button>`:''},
  scnStart(fid,n=10){
    const qs=this.state.qs||{},rank=m=>{const r=qs[bankId(m.q)];return !r?1:r.l===0?0:2+(r.c/Math.max(1,r.n))};
    const out=this.scnQs(fid).sort((a,b)=>rank(a)-rank(b)||Math.random()-.5).slice(0,n);
    if(!out.length){toast('No scenario questions for this exam yet.','amber');return}
    if(!this.guardNew())return;
    this.startRun({mode:'weak',steps:shuffle(out).map(mkMcqStep),label:`Scenario practice · ${out.length} questions`});
  }
});
