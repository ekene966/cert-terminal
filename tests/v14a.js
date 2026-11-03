const fs=require('fs');const {JSDOM}=require('jsdom');
const B=''+process.env.CT_SINGLE+'/';const html=fs.readFileSync(B+'index.html','utf8');
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'http://localhost/',beforeParse(w){w.scrollTo=()=>{};w.confirm=()=>true;w.HTMLCanvasElement.prototype.getContext=()=>null;
 w.fetch=async(u)=>{const path=B+String(u).replace(/^\.?\//,'');if(!fs.existsSync(path))return{ok:false,status:404,json:async()=>({})};return{ok:true,status:200,json:async()=>JSON.parse(fs.readFileSync(path,'utf8'))}}}});
let f=0;const ok=(c,m)=>{console.log((c?'PASS ':'FAIL ')+m);if(!c)f++};
setTimeout(async()=>{const w=dom.window,d=w.document,a=w.eval('app'),s=a.state;
 const H=d.documentElement;
 // ---- display settings
 ok(w.eval('app').state.ui.theme==='auto'&&/^(dark|light)$/.test(H.dataset.theme)&&H.dataset.fs==='m','defaults applied: theme follows the system (auto, resolved to '+H.dataset.theme+'), normal text');
 a.showView('settings');d.getElementById('cfg-fs').value='xl';d.getElementById('cfg-theme').value='light';d.getElementById('cfg-fx').value='off';a.setUi();
 ok(H.dataset.fs==='xl'&&H.dataset.theme==='light'&&H.dataset.fx==='off','setUi applies size, theme, effects');
 ok(JSON.parse(w.localStorage.getItem('certTerminalState')).ui.theme==='light','display choices persist');
 d.getElementById('cfg-theme').value='bogus';a.setUi();ok(s.ui.theme==='dark','invalid theme falls back to dark');
 s.ui={fs:'m',theme:'dark',fx:'on'};a.applyUi();
 // ---- undo
 s.track='CCNA';s.myCerts=['CCNA'];a.startWeak('ccna',5);await new Promise(r=>setTimeout(r,200));
 const S=a.session;ok(S&&S.active,'session started (mode '+(S&&S.mode)+')');
 let st=a.cur();let guard=0;while(st&&st.type!=='mcq'&&guard++<6){a.advance();st=a.cur()}
 ok(st&&st.type==='mcq','reached a multiple-choice step');
 const qsBefore=JSON.stringify(s.qs),domBefore=JSON.stringify(s.domains),histBefore=JSON.stringify(s.hist),stepNo=S.step;
 const wrong=(st.correctIndex+1)%st.options.length;
 a.answerMCQ(wrong);
 ok(S.graded===1&&S.answered,'answer recorded in the session');
 ok(JSON.stringify(s.qs)!==qsBefore||JSON.stringify(s.domains)!==domBefore,'answer changed saved stats');
 ok(!!d.getElementById('undo-btn'),'Undo button shown after a normal answer');
 a.undoLast();
 ok(JSON.stringify(s.qs)===qsBefore&&JSON.stringify(s.domains)===domBefore&&JSON.stringify(s.hist)===histBefore,'undo restores question stats, domains and history exactly');
 ok(S.graded===0&&S.correct===0&&S.xp===0&&S.missed.length===0&&S.step===stepNo&&!S.answered,'undo restores the session counters and the same question');
 ok(!d.getElementById('undo-btn')&&!d.getElementById('mcq-next').offsetParent&&true,'question is open again');
 a.answerMCQ(st.correctIndex);ok(S.graded===1&&S.correct===1,'can answer again after undo');
 a.undoLast();a.undoLast();ok(S.graded===0,'second undo is a no-op');
 // not offered in exam mode or for timed questions
 a.answerMCQ(wrong);
 S.mode='exam';a.undoSnap();ok(a._undo===null,'no snapshot in exam mode');S.mode='weak';
 // ---- backup reminder
 s.hist={};ok(!a.backupDue(),'no reminder before there is any history');
 for(let i=1;i<=3;i++)s.hist['2026-10-0'+i]={n:5,c:3,rd:{}};
 s.lastBackup=null;s.bkSnooze=null;s.autoBackup=false;
 ok(a.backupDue()&&/Back up your progress/.test(a.backupNote())&&/never/.test(a.backupNote()),'reminder shows when never backed up');
 a.snoozeBackup();ok(!a.backupDue()&&a.backupNote()==='','snooze hides it');
 s.bkSnooze=null;a.markBackup();ok(!a.backupDue(),'fresh backup hides it');
 s.lastBackup=new Date(Date.now()-8*864e5).toISOString();ok(a.backupDue(),'reminder returns after 8 days');
 s.autoBackup=true;a.fileHandle={};ok(!a.backupDue(),'no reminder when a linked backup file keeps itself current');a.fileHandle=null;s.autoBackup=false;
 a.showView('dash');ok(/Back up your progress/.test(d.getElementById('v-dash').textContent),'banner appears on the dashboard');
 w.URL.createObjectURL=()=>'blob:x';w.URL.revokeObjectURL=()=>{};w.HTMLAnchorElement.prototype.click=()=>{};a.markBackup();s.lastBackup=null;a.exportData();ok(!!s.lastBackup,'exporting a save file counts as a backup');
 console.log(f?'FAILS '+f:'ALL PASS');process.exit(0)},900);
