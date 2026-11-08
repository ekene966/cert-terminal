'use strict';
/* v14-62: fixed, objective-balanced mock exams ("Mock 1..5"). Built-in questions only (no AI), so a mock is reproducible and comparable between attempts.
   mockPlan() is pure: domains get slots by weight (same as the random exam), then each domain's slots are dealt round-robin across its objectives
   so every objective is hit before any is repeated. Mock k starts at a different objective offset and takes different questions, so Mocks 1 to 5 together
   cover far more of the syllabus than one random draw. The chosen question ids are stored (state.mocks) so a mock keeps its questions when the bank grows. */
function mockRng(seed){
  let h=1779033703^seed.length;for(let i=0;i<seed.length;i++){h=Math.imul(h^seed.charCodeAt(i),3432918353);h=h<<13|h>>>19}
  let a=h>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
}
function mockShuffle(arr,rng){const a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const mockNat=(a,b)=>String(a).localeCompare(String(b),undefined,{numeric:true});
/* doms [{short,w}], bank [{d,ob,q}], count MCQ slots, k = mock number (1..), returns bank items in a fixed, interleaved order */
function mockPlan(doms,bank,count,k,seed){
  const alloc=allocByWeight(doms,count),out=[],used=new Set(),off=Math.max(0,k-1);
  doms.forEach((d,i)=>{
    const n=alloc[i];if(!n)return;
    const by=new Map();bank.filter(m=>m.d===d.short).forEach(m=>{const o=m.ob||'';if(!by.has(o))by.set(o,[]);by.get(o).push(m)});
    const objs=[...by.keys()].sort(mockNat);if(!objs.length)return;
    const lists=new Map(objs.map(o=>[o,mockShuffle(by.get(o).sort((a,b)=>mockNat(a.q,b.q)),mockRng(seed+'|'+d.short+'|'+o))]));
    const per=Math.ceil(n/objs.length),start=(off*n)%objs.length,taken=new Map();let got=0;
    for(let p=0;got<n&&p<n*3+objs.length;p++){
      const o=objs[(start+p)%objs.length],L=lists.get(o),j=taken.get(o)||0;
      let q=null;for(let t=0;t<L.length&&!q;t++){const c=L[(off*per+j+t)%L.length];if(!used.has(c.q))q=c}
      if(!q){taken.set(o,j+1);continue}
      used.add(q.q);taken.set(o,j+1);out.push(q);got++;
    }
  });
  return mockShuffle(out,mockRng(seed+'|order|'+k));
}
Object.assign(app,{
  /* the question pool a mock draws from: shipped content only, never user packs, AI cache or hidden items */
  mockBank(track){const hid=hiddenSet();return MCQ_BANK.filter(m=>m.cp&&!m.pack&&SHORT2CERT[m.d]===track&&!hid.has(bankId(m.q)))},
  mockPool(track,count,k){
    const s=this.state,doms=DOMAINS.filter(d=>d.cert===track),bank=this.mockBank(track),seed=track+'|mock',key=track+'|'+k+'|'+count;
    // performance questions: built-in only, seeded; CCNA also gets seeded subnet tasks (genSubnet takes the rng), so the set is stable
    const pp=pbqPoolFor(track,[]).slice().sort((a,b)=>mockNat(a.title,b.title)),prng=mockRng(seed+'|pbq|'+k);
    const wantP=Math.min(Math.round(count*.12),pp.length+(track==='CCNA'?99:0)),pick=[];
    if(track==='CCNA')for(let i=0;i<Math.min(Math.max(1,Math.ceil(wantP/3)),wantP);i++)pick.push(genSubnet(prng));
    for(const e of mockShuffle(pp,prng)){if(pick.length>=wantP)break;pick.push(e)}
    const pbqs=mockShuffle(pick,prng).map(mkPbq);
    const slots=count-pbqs.length,planned=mockPlan(doms,bank,slots,k,seed),byId=new Map(bank.map(m=>[bankId(m.q),m]));
    if(!s.mocks)s.mocks={};
    const saved=s.mocks[key];let items;
    if(saved&&Array.isArray(saved.ids)){
      const have=saved.ids.map(id=>byId.get(id)).filter(Boolean),seen=new Set(have.map(m=>m.q));
      items=[...have];for(const m of planned){if(items.length>=slots)break;if(!seen.has(m.q)){seen.add(m.q);items.push(m)}} // replace removed questions, keep the rest
      items=items.slice(0,slots);
    }else items=planned;
    s.mocks[key]={n:count,ids:items.map(m=>bankId(m.q)),pbq:pbqs.map(p=>p.title)};this.save();
    const info=items.length+pbqs.length<count?`Only ${items.length+pbqs.length} of ${count} questions are available for a fixed mock of this exam.`:'';
    return{qs:[...pbqs,...items.map(m=>({...mkMcqStep(m),ob:m.ob,cp:m.cp}))],info};
  },
  mockObjTitle(cp,ob){
    const f=((this.content&&this.content.files)||[]).find(x=>x.id===cp);if(!f)return'';
    const ex=f.exams&&f.exams[this.examFor(f)];for(const d of ((ex&&ex.domains)||[]))for(const o of (d.objectives||[]))if(o.id===ob)return o.title;return'';
  },
  /* results block: how many objectives the sitting touched and the weakest ones (works for random exams too) */
  mockObjHTML(steps,scores){
    const by={};steps.forEach((q,k)=>{if(q.type==='pbq'||!q.ob)return;const key=q.cp+'|'+q.ob,b=by[key]||(by[key]={cp:q.cp,ob:q.ob,c:0,t:0});b.t++;b.c+=scores[k]||0});
    const rows=Object.values(by);if(!rows.length)return'';
    const objTotal=new Set(this.mockBank(SHORT2CERT[steps.find(q=>q.domain).domain]).filter(m=>m.cp===rows[0].cp).map(m=>m.ob)).size;
    const weak=rows.filter(r=>r.t>=1).sort((a,b)=>a.c/a.t-b.c/b.t||b.t-a.t).slice(0,8);
    return`<div class="box mb"><h2>By objective</h2><p class="tiny dim">This sitting touched ${rows.length}${objTotal?` of ${objTotal}`:''} objectives. Weakest first:</p><div class="tbl-wrap"><table><tbody>${weak.map(r=>`<tr><td>${esc(r.ob)} ${esc(this.mockObjTitle(r.cp,r.ob).slice(0,70))}</td><td>${r.c}/${r.t}</td></tr>`).join('')}</tbody></table></div></div>`;
  },
});
