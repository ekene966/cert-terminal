'use strict';
/* 32-diagnostics: local-only error capture and accessibility helpers.
   Nothing is sent anywhere. Errors are kept in a small ring buffer in this browser; the user chooses whether to copy a report.
   Reports are redacted: no API keys, no progress data, no URLs with query strings. */
const DX_KEY='certTerminalErrors',DX_MAX=30;
function dxRedact(t){
  return String(t==null?'':t)
    .replace(/(sk-[A-Za-z0-9_-]{8,}|AIza[A-Za-z0-9_-]{8,}|gsk_[A-Za-z0-9]{8,}|xai-[A-Za-z0-9]{8,}|Bearer\s+[A-Za-z0-9._-]{8,})/g,'[redacted]')
    .replace(/([?&](?:key|token|code|access|api_key)=)[^&\s]+/gi,'$1[redacted]')
    .replace(/https?:\/\/[^\s)'"]+/g,u=>{try{const x=new URL(u);return x.origin+x.pathname}catch(e){return'[url]'}})
    .slice(0,400);
}
function dxRead(){try{const a=JSON.parse(localStorage.getItem(DX_KEY)||'[]');return Array.isArray(a)?a:[]}catch(e){return[]}}
function dxRecord(kind,msg,where,stack){
  try{
    const a=dxRead();
    a.push({t:new Date().toISOString(),k:kind,m:dxRedact(msg),w:dxRedact(where),s:dxRedact(String(stack||'').split('\n').slice(0,4).join(' | '))});
    while(a.length>DX_MAX)a.shift();
    localStorage.setItem(DX_KEY,JSON.stringify(a));
  }catch(e){}
}
window.addEventListener('error',e=>{dxRecord('error',e.message,(e.filename||'').split('/').pop()+':'+(e.lineno||0),e.error&&e.error.stack)});
window.addEventListener('unhandledrejection',e=>{const r=e.reason;dxRecord('promise',r&&r.message||r,'',r&&r.stack)});
Object.assign(app,{
  dxReport(){
    const a=dxRead(),n=navigator,sw=('serviceWorker' in n)&&n.serviceWorker.controller?'controlling':'none';
    const lines=['CERT//TERMINAL diagnostic report (no progress data, no keys)',
      'time: '+new Date().toISOString(),
      'agent: '+dxRedact(n.userAgent),
      'screen: '+screen.width+'x'+screen.height+' @'+(window.devicePixelRatio||1)+', viewport '+innerWidth+'x'+innerHeight,
      'online: '+(n.onLine!==false)+', service worker: '+sw,
      'theme: '+((this.state.ui||{}).theme||'dark')+', content files: '+((this.content&&this.content.files||[]).length)+', content errors: '+((this.content&&this.content.errs||[]).length),
      'save blocked: '+this.dsBlocked+', save failures: '+this.dsErrN+', key protected: '+!!this.state.keyVault,
      'errors recorded: '+a.length];
    a.forEach(x=>lines.push('- '+x.t+' '+x.k+' '+x.m+(x.w?' @ '+x.w:'')+(x.s?' ['+x.s+']':'')));
    return lines.join('\n');
  },
  dxRender(){
    const el=document.getElementById('dx-box');if(!el)return;
    const n=dxRead().length;
    el.innerHTML=`<p class="small">${n?esc(n+' problem'+(n===1?'':'s')+' recorded on this device.'):'No problems recorded on this device.'} Nothing is sent anywhere. If something is wrong, copy the report and send it to the app owner.</p><div class="row"><button class="btn sm" data-click="app.dxCopy()">Copy report</button><button class="btn sm" data-click="app.dxClear()">Clear</button></div>`;
  },
  async dxCopy(){
    const t=this.dxReport();
    try{await navigator.clipboard.writeText(t);toast('Report copied.','g')}
    catch(e){try{const ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();document.execCommand('copy');ta.remove();toast('Report copied.','g')}catch(x){toast('Could not copy. Select the text from the download instead.','amber')}}
  },
  dxClear(){try{localStorage.removeItem(DX_KEY)}catch(e){}this.dxRender();toast('Cleared.','g')},
  /* ---- accessibility: focus and landmarks after a view change ---- */
  a11yAfterView(id){
    document.querySelectorAll('#nav button').forEach(b=>{if(b.dataset.v===id)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
    if(!this.a11yInit){this.a11yInit=true;return}   // leave focus alone on first load so the skip link is the first Tab stop
    const sec=document.getElementById('v-'+id);if(!sec)return;
    const lt=document.getElementById('lt-h'),h=(lt&&lt.offsetParent!==null)?lt:(sec.querySelector('h1,h2,.t-title')||sec);
    if(!h.hasAttribute('tabindex'))h.setAttribute('tabindex','-1');
    try{h.focus({preventScroll:true})}catch(e){}
  }
});
