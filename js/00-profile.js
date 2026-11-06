/* Runs in <head> before anything else reads storage. Local profiles: several people can share one device, each with their own progress,
   settings, API key and backups. The first profile ("p1") uses the original storage key, so existing data loads unchanged.
   A PIN is a privacy gate on a shared device, not encryption: the data stays readable to anyone with access to the browser profile itself. */
(function(){
  var RK='certTerminalProfiles',reg=null;
  try{var r=JSON.parse(localStorage.getItem(RK)||'null');if(r&&Array.isArray(r.list)&&r.list.length&&r.list.every(function(p){return p&&typeof p.id==='string'&&/^[a-z0-9]{1,12}$/.test(p.id)&&typeof p.name==='string'}))reg=r}catch(e){}
  if(!reg)reg={v:1,active:'p1',list:[{id:'p1',name:'Me',created:0}]};
  var cur=reg.list.filter(function(p){return p.id===reg.active})[0]||reg.list[0];
  var sfxOf=function(id){return id==='p1'?'':'.'+id},keyOf=function(id){return 'certTerminalState'+(id==='p1'?'':'.p.'+id)};
  var P={RK:RK,reg:reg,cur:cur,sfx:sfxOf(cur.id),key:keyOf(cur.id),keyOf:keyOf,sfxOf:sfxOf,
    save:function(){try{localStorage.setItem(RK,JSON.stringify(P.reg));return true}catch(e){return false}}};
  window.CT_PROF=P;
  var picked=false,ok='';try{picked=sessionStorage.getItem('ctPicked')==='1';ok=sessionStorage.getItem('ctOk')||''}catch(e){}
  if((reg.list.length>1&&!picked)||(cur.pin&&ok!==cur.id))document.documentElement.setAttribute('data-signin','1');
})();
