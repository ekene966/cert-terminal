'use strict';
/* v12.5: comfort settings (text size, theme, effects), undo of the last answer, backup reminder. */
const UNDO_SKIP=['exam','boss','incident'];            // timed or scored-as-a-whole modes: no take-backs
const UNDO_DROP=['apiKey','provs','provider','model','baseUrl','cached','sync','autoBackup','backupEnc','aiq','ui']; // never snapshotted or restored
const UI_DEFAULT={fs:'m',theme:'auto',fx:'on'};
Object.assign(app,{
  /* ---------- text size / theme / effects ---------- */
  applyUi(){
    const u=Object.assign({},UI_DEFAULT,this.state.ui||{}),h=document.documentElement;
    const mq=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)');
    h.dataset.fs=u.fs;h.dataset.theme=u.theme==='auto'?(mq&&mq.matches?'dark':'light'):u.theme;h.dataset.fx=u.fx;
    if(mq&&!this.uiMq){this.uiMq=mq;const f=()=>{if((this.state.ui||{}).theme==='auto'||!(this.state.ui||{}).theme)this.applyUi()};mq.addEventListener?mq.addEventListener('change',f):mq.addListener&&mq.addListener(f)}
    const tc=document.querySelector('meta[name="theme-color"]');if(tc)tc.setAttribute('content',h.dataset.theme==='light'?'#f2f2f7':'#000000');
  },
  fillUi(){
    const u=Object.assign({},UI_DEFAULT,this.state.ui||{});
    for(const [id,k] of [['cfg-fs','fs'],['cfg-theme','theme'],['cfg-fx','fx']]){const el=$(id);if(el)el.value=u[k]}
  },
  setUi(){
    const g=id=>{const el=$(id);return el?el.value:null};
    const fs=g('cfg-fs'),theme=g('cfg-theme'),fx=g('cfg-fx');
    this.state.ui={fs:['s','m','l','xl'].includes(fs)?fs:'m',theme:['dark','light','contrast'].includes(theme)?theme:'dark',fx:fx==='off'?'off':'on'};
    this.applyUi();this.save();
  },

  /* ---------- undo the last answer (plain multiple choice only) ---------- */
  undoSnap(){
    this._undo=null;
    const S=this.session,st=this.cur();
    if(!S||!S.active||!st||UNDO_SKIP.includes(S.mode)||st.timeLimit)return;
    const keep={};for(const k of Object.keys(this.state))if(!UNDO_DROP.includes(k))keep[k]=this.state[k];
    this._undo={S,step:S.step,state:JSON.stringify(keep),graded:S.graded,correct:S.correct,xp:S.xp,missed:S.missed.length,grad:S.graduated};
  },
  undoShow(){
    const u=this._undo,fb=$('mcq-fb');
    if(!u||!fb||u.S!==this.session)return;
    const row=fb.querySelector('.row');if(!row)return;
    row.insertAdjacentHTML('afterbegin','<button class="btn sm amber" id="undo-btn" data-click="app.undoLast()" title="Take this answer back and try again (U)">Undo answer [U]</button>');
  },
  undoLast(){
    const u=this._undo,S=this.session;
    if(!u||u.S!==S||!S.active||S.step!==u.step||!S.answered)return;
    const snap=JSON.parse(u.state);
    for(const k of Object.keys(snap))this.state[k]=snap[k];
    S.graded=u.graded;S.correct=u.correct;S.xp=u.xp;S.missed.length=u.missed;S.graduated=u.grad;
    this._undo=null;
    try{this.rebuildAiIdx()}catch(e){}
    this.save();this.renderStep();toast('Answer taken back. Try again.','c');
  },

  /* ---------- backup reminder ---------- */
  markBackup(){this.state.lastBackup=new Date().toISOString()},
  backupDue(){
    const s=this.state;
    if(Object.keys(s.hist||{}).length<3)return false;                 // nothing worth saving yet
    if(s.autoBackup&&this.fileHandle)return false;                    // linked file keeps itself current
    if(s.bkSnooze&&Date.now()<Date.parse(s.bkSnooze))return false;
    return !s.lastBackup||Date.now()-Date.parse(s.lastBackup)>7*864e5;
  },
  backupNote(){
    if(!this.backupDue())return '';
    const last=this.state.lastBackup?Math.floor((Date.now()-Date.parse(this.state.lastBackup))/864e5)+' days ago':'never';
    return `<div class="nudge"><b class="a">Back up your progress.</b> Last backup: ${last}. Your progress lives only in this browser, so clearing site data would erase it.<div class="row mt"><button class="btn sm" data-click="app.backupNowThen()">Back up now</button><button class="btn sm dim" data-click="app.snoozeBackup()">Remind me in 3 days</button></div></div>`;
  },
  async backupNowThen(){await this.backupNow();this.renderDash()},
  snoozeBackup(){this.state.bkSnooze=new Date(Date.now()+3*864e5).toISOString();this.save();this.renderDash()}
});
