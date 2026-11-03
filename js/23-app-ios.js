'use strict';
/* v13: UI for the IOS simulator labs (engine in 21-ios-sim.js, lab data in 22-ios-labs.js). */
DRILL_MODES.push('ioslab');
Object.assign(app,{
  /* ---------- dashboard panel ---------- */
  iosVisible(){const m=this.state.myCerts||[];return !m.length||m.includes('CCNA')||this.state.track==='CCNA'||this.state.track==='Mixed'},
  iosPanel(){
    if(!this.iosVisible())return '';
    const best=this.state.ios||{};
    const rows=IOS_LABS.map(L=>{
      const b=best[L.id],tag=b?`<span class="${b.best>=1?'g':'a'}">${Math.round(100*b.best)}%</span>`:'<span class="dim">new</span>';
      return `<div class="row" style="justify-content:space-between;align-items:center;margin:4px 0"><span class="small"><b>${L.n}.</b> ${esc(L.title)} <span class="tiny dim">· ${esc(L.obj)} · ${esc(L.level)}</span></span><span class="row">${tag}<button class="btn sm cyan" data-click="app.startIosLab('${L.id}')">${b?'Retry':'Start'}</button></span></div>`;
    }).join('');
    const done=Object.keys(best).length;
    return `<details class="row-disc"><summary>CCNA hands-on: IOS labs <span class="tiny dim">(${done}/${IOS_LABS.length} tried)</span></summary><p class="small dim" style="margin:8px 0">A simulated Cisco router or switch. Type real commands; each task is checked from the device state. Abbreviations, <b>?</b> help, Tab completion and show commands work. Only a subset of IOS is supported.</p>${rows}</details>`;
  },
  startIosLab(id){
    const L=IOS_LABS.find(x=>x.id===id);if(!L||!this.guardNew())return;
    this.startRun({mode:'ioslab',steps:[{type:'ioslab',labId:id,domain:L.domain}],label:'IOS lab '+L.n+' · '+L.title});
  },

  /* ---------- lab screen ---------- */
  render_ioslab(st){
    const L=IOS_LABS.find(x=>x.id===st.labId),S=this.session;
    S.ios={L,dev:new IosDevice(L.dev),hi:-1,hints:0,done:false};
    $('step-area').innerHTML=`<div class="box dim mb"><div class="tiny c upper">Cisco IOS lab ${L.n} · ${esc(L.obj)} · ${esc(L.level)}</div><h3 style="margin:6px 0">${esc(L.title)}</h3><div class="small" style="white-space:pre-wrap">${esc(L.scenario)}</div><pre class="codebox mt">${esc(L.topo)}</pre></div>
    <div class="ios-grid">
      <div class="box dim"><div class="tiny c upper">Tasks <span id="ios-count"></span></div><div id="ios-tasks" class="small mt"></div></div>
      <div>
        <div class="term ios-term" data-click="$('ios-in').focus()"><div id="ios-out" class="term-out"></div><div class="term-line"><span id="ios-prompt" class="g"></span><input id="ios-in" class="grow" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Terminal input" data-keydown="app.iosKey(event)"></div></div>
        <div class="row mt"><button class="btn sm amber" id="ios-hint" data-click="app.iosHint()">Hint (−5%)</button><button class="btn sm" data-click="app.iosReset()">Reset device</button><button class="btn sm dim" id="ios-fin" data-click="app.iosFinish()">Finish lab</button><span class="tiny dim">? = help · Tab = complete · ↑↓ = history</span></div>
      </div>
    </div>
    <div id="ios-fb" class="box mt h"></div><div class="right mt"><button id="ios-next" class="btn h" data-click="app.advance()">Finish »</button></div>`;
    this.iosBanner();this.iosUpdate();setTimeout(()=>{const i=$('ios-in');i&&i.focus()},80);
  },
  iosBanner(){
    const I=this.session.ios,o=$('ios-out');o.textContent='';
    this.iosOut('CERT//OS simulator: Cisco IOS ('+(I.L.dev.type==='switch'?'switch':'router')+'). A subset of IOS is supported. Type ? for help.','dim');
    if(I.L.dev.start==='user')this.iosOut('\nUser Access Verification\n','dim');
  },
  iosOut(t,cls=''){const o=$('ios-out');if(!o)return;const d=document.createElement('div');if(cls)d.className=cls;d.textContent=t;o.appendChild(d);o.scrollTop=o.scrollHeight},
  iosUpdate(){
    const I=this.session.ios,dev=I.dev;
    $('ios-prompt').textContent=dev.prompt()+' ';
    let n=0;
    $('ios-tasks').innerHTML=I.L.tasks.map(t=>{let ok=false;try{ok=!!t.test(dev)}catch(e){}if(ok)n++;return `<div class="ios-task ${ok?'g':'dim'}"><span>${ok?'✓':'○'}</span> <span>${esc(t.t)}</span></div>`}).join('');
    $('ios-count').textContent=`(${n}/${I.L.tasks.length})`;
    I.passed=n;
    return n;
  },
  iosKey(e){
    const I=this.session.ios;if(!I||I.done)return;const inp=e.target,dev=I.dev;
    if(e.key==='Enter'){e.preventDefault();const v=inp.value;inp.value='';this.iosRun(v)}
    else if(e.key==='Tab'){e.preventDefault();inp.value=dev.complete(inp.value)}
    else if(e.key==='?'){e.preventDefault();this.iosOut(dev.prompt()+' '+inp.value+'?','dim');const h=dev.help(inp.value);this.iosOut(h.length?h.join('   '):'% Unrecognized command','a')}
    else if(e.key==='ArrowUp'){e.preventDefault();if(dev.hist.length&&I.hi<dev.hist.length-1){I.hi++;inp.value=dev.hist[dev.hist.length-1-I.hi]}}
    else if(e.key==='ArrowDown'){e.preventDefault();if(I.hi>0){I.hi--;inp.value=dev.hist[dev.hist.length-1-I.hi]}else{I.hi=-1;inp.value=''}}
  },
  iosRun(raw){
    const I=this.session.ios;if(!I||I.done)return;const dev=I.dev;
    const pr=dev.prompt();this.iosOut(pr+' '+raw);I.hi=-1;
    if(!raw.trim())return;
    const r=dev.run(raw);
    if(r.err){
      if(r.col!==undefined&&r.col!==-1){
        let col=r.col;if(col===-2){const m=raw.match(/\S+\s*$/);col=m?raw.length-m[0].length:0}
        this.iosOut(' '.repeat(pr.length+1+col)+'^','r');
      }
      this.iosOut(r.err,'r');sfx.bad();
    }else if(r.out)this.iosOut(r.out);
    const n=this.iosUpdate();
    if(n===I.L.tasks.length&&!I.done){this.iosOut('\n[all tasks complete]','g');setTimeout(()=>{if(this.session.ios===I&&!I.done)this.iosFinish()},700)}
  },
  iosHint(){
    const I=this.session.ios;if(!I||I.done)return;
    const t=I.L.tasks.find(x=>{let ok=false;try{ok=!!x.test(I.dev)}catch(e){}return !ok});if(!t)return;
    I.hints++;this.iosOut('[HINT] '+t.hint,'a');
  },
  iosReset(){
    const I=this.session.ios;if(!I||I.done)return;
    I.dev=new IosDevice(I.L.dev);I.hi=-1;this.iosBanner();this.iosUpdate();$('ios-in').focus();toast('Device reset to its starting configuration.','c');
  },
  iosFinish(){
    const S=this.session,I=S.ios;if(!I||I.done)return;I.done=true;
    const L=I.L,total=L.tasks.length;let n=0;const res=L.tasks.map(t=>{let ok=false;try{ok=!!t.test(I.dev)}catch(e){}if(ok)n++;return ok});
    const ratio=Math.max(0,n/total-0.05*I.hints);
    S.graded++;S.correct+=ratio;S.xp+=Math.round(150*ratio);
    const s=this.state;s.ios=s.ios||{};const prev=s.ios[L.id]||{best:0,n:0};s.ios[L.id]={best:Math.max(prev.best,ratio),n:prev.n+1,last:localDate()};
    if(ratio>=1&&!I.hints)s.labsPerfect=(s.labsPerfect||0)+1;
    const d=s.domains[L.domain]||(s.domains[L.domain]={correct:0,total:0});d.total++;d.correct+=ratio;
    if(n<total)S.missed.push({t:'IOS lab: '+L.title,kw:L.title,d:L.domain});
    $('ios-in').disabled=true;$('ios-hint').disabled=true;$('ios-fin').disabled=true;
    const fb=$('ios-fb');fb.classList.remove('h');fb.className='box mt '+(n===total?'':'amber');
    fb.innerHTML=`<b class="${n===total?'g':'a'}">${n===total?'LAB COMPLETE':'LAB ENDED'} · ${n}/${total} tasks${I.hints?` · ${I.hints} hint${I.hints>1?'s':''} used`:''} · ${Math.round(100*ratio)}%</b>
      <div class="small mt">${L.tasks.map((t,i)=>`<div class="${res[i]?'g':'r'}">${res[i]?'✓':'✗'} ${esc(t.t)}</div>`).join('')}</div>
      <p class="small mt">${esc(L.why)}</p>
      <details class="mt"><summary class="tiny">Reference solution</summary><pre class="codebox">${esc(L.solution.join('\n'))}</pre></details>`;
    $('ios-next').classList.remove('h');this.xpBadge();this.save();sfx.ok();
  }
});
