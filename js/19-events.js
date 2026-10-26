'use strict';
/* CERT//TERMINAL — event delegation (design adapted from the sibling branch). Classic script: shares one global scope with the other js/*.js files (load order in index.html).
   Markup uses data-click / data-input / data-change / data-keydown instead of inline on* attributes, so the page can run
   under a Content-Security-Policy without 'unsafe-inline' scripts. The attribute value is NOT evaluated as JavaScript: it is
   parsed by parseCalls() below, which only accepts calls to app methods (or speak) with simple literal arguments. */

const EVENT_ATTRS={click:'data-click',input:'data-input',change:'data-change',keydown:'data-keydown'};

/* "app.pbqMove(3,-1); event.preventDefault()" -> [{fn:'pbqMove',args:[{n:3},{n:-1}]}, ...]  (pure, no side effects) */
function splitTop(s,sep){
  const out=[];let cur='',q='';
  for(const c of s){
    if(q){cur+=c;if(c===q)q='';continue}
    if(c==="'"||c==='"'){q=c;cur+=c;continue}
    if(c===sep){out.push(cur);cur='';continue}
    cur+=c;
  }
  out.push(cur);
  return out;
}
function parseArg(a){
  a=a.trim();
  let m;
  if((m=a.match(/^'([^']*)'$/))||(m=a.match(/^"([^"]*)"$/)))return{lit:m[1]};
  if(/^-?\d+(\.\d+)?$/.test(a))return{lit:Number(a)};
  if(a==='true')return{lit:true};
  if(a==='false')return{lit:false};
  if(a==='null')return{lit:null};
  if(a==='this'||a==='event')return{ref:a};
  if(/^this\.(value|textContent|checked)$/.test(a)||/^this\.dataset\.[a-zA-Z]+$/.test(a))return{ref:a};
  throw new Error('unsupported argument: '+a);
}
const EVENT_CACHE=new Map();
function parseCalls(src){
  if(EVENT_CACHE.has(src))return EVENT_CACHE.get(src);
  const calls=[];
  for(const part of splitTop(String(src),';')){
    const s=part.trim();if(!s)continue;
    let m;
    if(s==='event.preventDefault()'){calls.push({fn:'preventDefault',args:[]});continue}
    if((m=s.match(/^\$\('([\w-]+)'\)\.(click|focus)\(\)$/))){calls.push({dom:m[2],id:m[1],args:[]});continue}
    if(!(m=s.match(/^(app\.)?([A-Za-z_]\w*)\((.*)\)$/s)))throw new Error('unsupported handler: '+s);
    const inner=m[3].trim();
    calls.push({fn:m[2],onApp:!!m[1],args:inner?splitTop(inner,',').map(parseArg):[]});
  }
  EVENT_CACHE.set(src,calls);
  return calls;
}
function resolveArg(a,el,ev){
  if('lit' in a)return a.lit;
  if(a.ref==='this')return el;
  if(a.ref==='event')return ev;
  return a.ref.slice(5).split('.').reduce((o,k)=>o&&o[k],el);
}
function runCalls(src,el,ev){
  for(const c of parseCalls(src)){
    if(c.dom){const t=document.getElementById(c.id);if(t)t[c.dom]();continue}
    if(c.fn==='preventDefault'){ev.preventDefault();continue}
    const args=c.args.map(a=>resolveArg(a,el,ev));
    if(c.onApp){
      if(typeof app[c.fn]!=='function')throw new Error('no such app method: '+c.fn);
      app[c.fn](...args);
    }else if(c.fn==='speak')speak(...args);
    else throw new Error('handler not allowed: '+c.fn);
  }
}

/* One listener per event type. Walks from the target up to the document like native bubbling would, so nested handlers
   still fire inner-to-outer and a handler that calls event.stopPropagation() still stops the walk (and the other
   document-level listeners, which the old inline handlers would also never have reached). */
function dispatchEvent_(ev){
  const attr=EVENT_ATTRS[ev.type];
  const chain=[];
  for(let el=ev.target;el&&el.nodeType===1;el=el.parentElement)if(el.hasAttribute(attr))chain.push(el);
  for(const el of chain){
    if(ev.type==='keydown'){
      const want=el.getAttribute('data-key');
      if(want&&ev.key!==want)continue;
      if(el.getAttribute('data-key-shift')==='no'&&ev.shiftKey)continue;
    }
    try{runCalls(el.getAttribute(attr),el,ev)}catch(err){console.error('CERT//TERMINAL handler failed',err)}
    if(ev.cancelBubble){ev.stopImmediatePropagation();break}
  }
}
for(const type of Object.keys(EVENT_ATTRS))document.addEventListener(type,dispatchEvent_);
