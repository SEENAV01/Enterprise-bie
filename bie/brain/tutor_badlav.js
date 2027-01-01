// A transient view owned by the tutor. No writes to the player, film or diaries.
(function(){
'use strict';
const el=(tag,c,t)=>{const a=document.createElement(tag);a.className=c;if(t!=null)a.textContent=t;return a};
const button=(c,t,fn)=>{const a=el('button',c,t);a.type='button';a.onclick=fn;return a};
const clone=x=>JSON.parse(JSON.stringify(x));
const fmt=x=>String(Math.round(100*x)/100);
const style=el('style','','.bview{position:fixed;inset:0;z-index:95;margin:auto;padding:0;width:100%;height:100%;max-width:none;max-height:none;border:0;background:#081b25;color:#eff8f7;overflow:auto;font:500 16px/1.35 system-ui,sans-serif;color-scheme:dark}'+
'.bview *{box-sizing:border-box}.bview::backdrop{background:#081b25}.binner{width:min(100%,1150px);min-height:100%;display:flex;flex-direction:column;justify-content:center;margin:auto;gap:12px;padding:clamp(10px,2vw,26px)}'+
'.bview button{color:#f0f9fb;font:600 15px system-ui;padding:9px 14px;cursor:pointer;min-height:44px;border:1px solid #52717c;border-radius:12px;background:#193541;white-space:nowrap}.bview button:hover{background:#2d5662}.bview .bgo{background:#9befd1;color:#09252b;border:none;min-width:86px}.btop,.bctl,.bresult{display:flex;align-items:center;gap:12px}.btop{justify-content:space-between}.btitle{font-size:clamp(17px,2.2vw,25px);font-weight:700;line-height:1.18}.bview .bsmall{font-size:13px;color:#bfd7de}'+
'.bpanel{position:relative;flex:1;overflow:hidden;background:#132e3a;border-radius:15px;border:1px solid #33515d;min-width:0}.bpair{display:flex;gap:12px}.bpanel canvas{display:block;width:100%;height:auto;touch-action:none}.bhead{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;font-weight:650;font-size:15px;gap:4px;line-height:1.25}.bhead span{font-size:14px;color:#9befd1}.bpair .bpanel:nth-child(2) .bhead span{color:#ffd891}'+
'.bctl input{accent-color:#91f2d3;flex:1;min-width:40px;height:38px;cursor:pointer}.bctl output{font-variant-numeric:tabular-nums;min-width:57px;text-align:right}.bresult{background:#102c37;border-radius:14px;padding:12px 16px;gap:9px;min-height:54px;flex-wrap:wrap}.bresult b{color:#ffda99}.bresult span{font-size:14px}.bview .btab{min-height:40px;padding:6px 10px;font-size:14px}.btab[aria-pressed=true]{color:#142732;background:#ffda99}.bconfirm{padding:25px;background:#153642;border-radius:18px;display:grid;gap:18px}.bconfirm strong{font-size:21px}.bconfirm .bgo{justify-self:start}'+
'.bstrip{display:flex;gap:6px;max-width:100%;overflow-x:auto;align-items:center}.bcause{color:#ffdb93}.bsolo{max-width:min(100%,90vh);width:100%;margin:auto}.bview.bquiet .bhead,.bview.bquiet .btitle,.bview.bquiet .bresult,.bview.bquiet output{visibility:hidden}'+
'@media(max-aspect-ratio:1/1){.bpair{flex-direction:column;gap:9px}.binner{gap:10px}.bpanel{flex:none}.bpair .bpanel{width:min(100%,45vh);margin:auto}.bresult{padding:10px}.bctl{gap:7px}.bview button{padding:8px 10px}.bhead{padding:6px 11px}}'+
'@media(min-aspect-ratio:1/1) and (max-height:580px){.binner{padding:6px 12px;gap:5px}.bpair,.bsolo{width:min(100%,calc((100vh - 195px)*3.55));margin:0 auto}.bsolo{max-width:calc((100vh - 205px)*1.78)}.bhead{padding:4px 10px;font-size:14px}.bresult{padding:6px 10px;min-height:38px;font-size:14px}.btop,.bctl{gap:8px}.bview .btab{min-height:34px}.bview .bsmall{display:none}.bstrip{flex:1;min-width:120px}.bresult{flex-wrap:nowrap}.bview .btab{font-size:13px}.bview button{min-height:40px}}');
style.textContent+=`.bview .btop{display:grid;grid-template-columns:auto minmax(0,1fr) auto auto;gap:8px}
.bview .btitle{font-size:clamp(15px,2.1vw,22px);overflow-wrap:anywhere}
.bview .btop .bask{color:#09221f;background:#9befd1;border-color:#9befd1}
.bview .bstrip{display:grid;gap:6px;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));width:100%;flex:none;overflow:visible}
.bview .bstrip .btab{white-space:normal;padding:5px;min-width:0;line-height:1.2;font-size:13px;overflow-wrap:anywhere}
.bview .bresult{flex-wrap:wrap;margin:0;width:100%;min-width:0}
.bview .bresult.blinks{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:12px;row-gap:6px}
.blinks .bstrip{grid-column:1 / -1}
.bview .bctl[hidden]{display:none}
.bview .binner{min-width:0}
.bview .bctl input{flex:1 1 40px}
.bview .bsmall,.bview .btitle,.bview .bnote{line-height:1.32}
.bview .breading{align-items:center;justify-content:center}
.bview .bnote{max-width:76ch;font-size:16px;text-align:center}
.bview .bfollow{position:absolute;top:0;left:0;right:0;z-index:4;background:#112e3b;padding:14px max(14px,calc((100% - 760px)/2));border-bottom:1px solid #54707b;box-shadow:0 10px 40px #0412199e}
.bfollow form{display:flex;align-items:center;gap:8px}
.bfollow input{min-width:0;flex:1;width:100%;font:16px system-ui;border-radius:10px;border:1px solid #68868d;background:#08202c;color:white;padding:12px}
.bfollow .bopts{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:9px}
.bfollow .bopts button{white-space:normal;text-align:left}
.bfollow .bopts:empty{display:none}
.bview .bpanel,.bview .bhead{overflow-wrap:anywhere}
@media(max-width:620px) and (orientation:portrait){
 .bview .btop{grid-template-columns:auto 1fr auto;gap:6px}
 .bview .btitle{grid-column:1 / -1;grid-row:2;justify-self:center}
 .bview .btop .bask{justify-self:center}
 .bview .bstrip{grid-template-columns:repeat(2,minmax(0,1fr));gap:5px}
 .bview .bresult.blinks{padding:8px;gap:5px}
 .bview .bresult span{font-size:13px}
 .bview .bpair .bpanel{width:min(100%,40vh)}
 .bview .binner{padding:9px;gap:8px}
 .bview .bctl{gap:5px}
 .bview .bctl .bgo{min-width:65px}
 .bview .bhead{font-size:14px}
 .bview .bfollow{padding:10px}
 .bview .bfollow button{padding:6px 9px}
}
@media(orientation:landscape) and (max-height:580px){
 .bview .btop button,.bview .bctl button{min-height:36px;padding:6px 11px}
 .bview .binner{padding:6px 10px;gap:4px}
 .bview .bresult.blinks{padding:5px 9px;gap:4px 10px;min-height:0}
 .bview .bstrip{grid-template-columns:repeat(auto-fit,minmax(min(112px,100%),1fr));gap:5px}
 .bview .bstrip .btab{font-size:12.5px;padding:4px;min-height:36px}
 .bview .bpair{width:min(100%,calc((100dvh - 203px)*3.50))}
 .bview .bsolo{width:min(100%,calc((100dvh - 183px)*1.77))}
 .bview .bhead{padding:4px 8px}
 .bview .bnote{font-size:14px;max-width:100%}
 .bview .bctl input{height:30px;margin:0}
 .bview .btitle{text-align:center;font-size:17px}
}
`;
document.head.append(style);
function panel(parent,name,ratio=16/9){
 const box=el('div','bpanel'),h=el('div','bhead',name),stat=el('span',''),cv=el('canvas','');
 cv.setAttribute('role','img');cv.setAttribute('aria-label',name);
 h.append(stat);if(name)box.append(h);box.append(cv);parent.append(box);
 function ctx(){
  const w=Math.max(1,Math.round(cv.clientWidth*Math.min(devicePixelRatio||1,2))),h=Math.round(w/ratio);
  if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h;}
  const c=cv.getContext('2d');c.setTransform(w/100,0,0,w/100,0,0);c.clearRect(0,0,100,100/ratio);
  return c;
 }
 return {stat,cv,ctx};
}
function line(c,a,b,col,w=.6){c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(...a);c.lineTo(...b);c.stroke();}
function disc(c,x,y,r,col,stroke,w=.5){
 c.beginPath();c.arc(x,y,r,0,Math.PI*2);
 if(col){c.fillStyle=col;c.fill();}if(stroke){c.lineWidth=w;c.strokeStyle=stroke;c.stroke();}
}
function ring(c,p,r,col){disc(c,...p,r,null,'#062432bb',1.5);disc(c,...p,r,null,col,.8);}
function arrow(c,a,b,col){
 const t=Math.atan2(b[1]-a[1],b[0]-a[0]),tip=Math.min(2.8,Math.hypot(b[1]-a[1],b[0]-a[0])*.48);line(c,a,b,col,.75);
 for(const d of [-.52,.52])line(c,b,[b[0]-tip*Math.cos(t+d),b[1]-tip*Math.sin(t+d)],col,.75);
}
function label(c,p,text,size=3.5,color='#f1fffe',align='center'){
 c.font='bold '+size+'px system-ui';c.fillStyle=color;c.textAlign=align;c.fillText(text,...p);
}
function midpoint(b){return [(b[0]+b[2])/2,(b[1]+b[3])/2];}
async function chain(v){
 const {film,pack,a,n,main,res}=v;
 const suit=s=>s?.ghatna?.g?.manch&&Object.keys(pack.chain.graph).every(id=>s.ghatna.g.hisse.some(h=>h.id===id));
 const source=suit(v.shot)?v.shot:film.shots.find(suit),g=clone(source.ghatna.g);
 // Retain the original moving bodies and paths. Strip events scripted to the narrator's clock.
 if(g.kahani)Object.assign(g.kahani,{haalat:{},pal:{},teer:[],khaali:[],yaad:[],socha:[],ghata:[],koshish:[]});
 for(const x of Object.values(g.kahani?.ujala||{}))x.kab=[];
 const M=window.MANCH[g.duniya](g,{tasveer:{[g.manch.tasveer]:source.img},saaman:film.ghatna_saaman||{},kit:film.ghatna_kit||{}});
 const {runs,graph}=pack.chain,blocked=a.kya==='band'||!!n.focus,two=blocked||!!n.pair;
 const ids=n.pair||[n.part,n.part],base=new Kaal(clone(runs.base),g),alt=blocked?new Kaal(clone(runs[n.part]),g):base;
 main.className=two?'bpair':'bsolo';
 const panes=[panel(main,blocked?'Original':graph[ids[0]].naam)];
 if(two)panes.push(panel(main,blocked?n.naam+' off':graph[ids[1]].naam));
 const cut=blocked?n.band_se:0;
 v.lo=blocked?Math.max(0,cut-1.4):0;
 v.hi=blocked?alt.T:Math.min(base.T,Math.max(...ids.map(i=>base.kaamF[i]?.[0]?.t1||0))+5);
 v.start=blocked?Math.max(v.lo,cut-.8):0;
 v.seconds=blocked?14:8;
 const caption=el('span',''),why=el('span','bcause');
 res.append(caption,why);
 let selected=n.focus||null;
 if(n.focus)v.start=Math.max(cut,(n.alag[n.focus]||cut)-.45);
 if(blocked){
  const list=Object.entries(n.alag).filter(([id,t])=>graph[id]&&Number.isFinite(t)&&t>=cut).sort((a,b)=>a[1]-b[1]);
  res.classList.add('blinks');
  const strip=el('div','bstrip');res.append(strip);
  for(const [id,t] of list){
   const name=graph[id].naam;
   const b=button('btab',name+' · '+fmt(t)+'\u00a0s',()=>{
    selected=id;
    for(const item of res.querySelectorAll('button'))item.setAttribute('aria-pressed',String(b===item));
    v.seek(Math.min(alt.T,Math.max(cut,n.alag[id]??t)+.3));
   });b.setAttribute('aria-pressed',String(id===selected));strip.append(b);
  }
 }
 await M.taiyaar;
 const pos=(id,K,t)=>midpoint(M.box(id,K,t));
 function mark(c,id,K,t,color){
  const b=M.box(id,K,t);if(!b)return;
  const p=midpoint(b);ring(c,p,Math.max(4.4,Math.min(12,Math.max(b[2]-b[0],b[3]-b[1])*.51)),color);
 }
 function move(c,p,q){
  const dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy)||1;
  const at=f=>[p[0]+dx*f,p[1]+dy*f],end=at(Math.max(.55,1-4/l));
  arrow(c,at(Math.min(.4,4/l)),end,'#ffeb99');
 }
 return t=>{
  let pick=selected;
  if(blocked&&!pick){
   // Keep each causal step on screen long enough to inspect, even for close events.
   const ready=Object.keys(n.alag).filter(id=>n.alag[id]<=t).sort((p,q)=>n.alag[p]-n.alag[q]);
   if(ready.length)pick=ready[Math.min(ready.length-1,Math.floor((t-n.alag[ready[0]])/3.1))];
  }
  for(const [j,pane] of panes.entries()){
   const K=j?alt:base,c=pane.ctx(),id=ids[j],W=pane.cv.width,H=pane.cv.height;
   c.setTransform(1,0,0,1,0,0);
   M.draw(c,K,t,{W,H,k:W/100,x:50,y:28.125,now:t,marks:[],ank:{},bechehra:true,maun:true,naam:{},thar:false});
   c.setTransform(W/100,0,0,W/100,0,0);
   if(blocked){
    const off=j&&t>=cut,point=pos(id,K,t);
    pane.stat.textContent=j&&blocked?(off?'Blocked at ':'Block at ')+fmt(cut)+' s':'Running';
    mark(c,id,K,t,off?'#ffad8e':'#a0ffdf');
    if(off){
     disc(c,...point,3.8,'#ac321c','#fff',.45);
     for(const sign of [-1,1])line(c,[point[0]-1.9,point[1]-1.9*sign],[point[0]+1.9,point[1]+1.9*sign],'#fff',.8);
     for(const [key,r] of Object.entries(n.seats)){
      const [kind,place]=key.split('@'),pt=g.manch.jagah[place]?.spots[kind]?.[0];
      if(!pt)continue;
      const full=(r.levels.filter(z=>z[0]<=t).at(-1)?.[1]||0)>0;
      if(!full)c.setLineDash([.9,.65]);ring(c,pt,2.55+.22*Math.sin(t*5),full?'#ffd164':'#f6ffff');c.setLineDash([]);
     }
    }
    if(pick&&t>=(n.alag[pick]??cut))mark(c,pick,K,t,j?'#ffdb78':'#afffed');
   }else{
    const side=a.kya==='asli'?(graph[id].out.length?'out':'in'):a.disha||'in',links=n.links||graph[id][side];
    const route=links[0],p=pos(id,K,t);
    mark(c,id,K,t,'#fff0aa');
    if(route){
     const peer=pos(route.id,K,t);mark(c,route.id,K,t,'#a5ffef');
     move(c,...(side==='in'?[peer,p]:[p,peer]));
     pane.stat.textContent=side==='in'?'From '+route.naam:'To '+route.naam;
    }
   }
  }
  if(blocked){
   const name=graph[pick]?.naam,reason=t>=(n.alag[pick]??cut)?n.kyun[name]?.[0]:null;
   caption.textContent='First difference';
   why.textContent=reason?name+(reason.wajah==='khaali'?' needs input':' has no free space'):'Watch the transfer';
  }else caption.textContent=a.kya==='asli'?n.naam+' stays on':n.links?n.links.map(r=>a.disha==='in'?r.naam+' → '+n.naam:n.naam+' → '+r.naam).join(' · '):n.parts.map(r=>r.naam+' → '+(r.out[0]?.naam||'end')).join('   /   ');
 };
}
// The photos already exist in the player. No generated or morphed intermediate states.
async function picture(v){
 const {film,pack,n,main,res}=v,lesson=!!n.op,link=n.frame;
 const sent=link?film.shots.find(x=>x.id===link.shot)?.sentences[link.idx]:null;
 const group=pack.photos?.[n.photo];
 const info=k=>group?.refs[k],from=ref=>film.shots.find(s=>s.id===ref.shot)?.sentences[ref.sentence]?.clip?.frames?.[ref.frame];
 const other=Object.keys(group?.refs||{});
 const sequence=group?.timeline[String(n.n||v.line)]||[];
 const current=v.prevPhoto?.world===n.photo?v.prevPhoto.name:group?.timeline[String(v.line)]?.at(-1);
 let active=n.avastha||sequence.at(-1);
 if(!active&&group)active=other.at(-1);
 let first=lesson?sequence[0]:current;
 if(lesson&&sequence.length<2)first=null;
 else if(!first||first===active)first=other.find(x=>x!==active);
 const display=state=>pack.stateNames?.[state]||state;
 const captions=lesson?[n.screen||sent?.en].filter(Boolean):[];
 const note=el('span','bnote',captions.join(' '));
 if(lesson&&n.op==='kyun'&&sent){
   const i=film.shots.findIndex(x=>x.id===link.shot),prev=film.shots[i]?.sentences[link.idx-1];
   if(prev?.en&&prev.en.length+(sent.en||'').length<=185)note.textContent=prev.en+' '+sent.en;
 }
 const two=group&&first&&active;
 main.className=two?'bpair':'bsolo';
 const loaded=[];
 if(two){
  for(const state of [first,active]){
   const ref=info(state),src=ref&&from(ref);
   if(!src)throw new Error('Frame missing');
   loaded.push(await image(src));
  }
 }else{
   const ref=film.shots.find(x=>x.id===link?.shot);
   const src=sent?.clip?.frames?.at(-1)||ref?.img;
   if(!src)throw new Error('Frame missing');
   loaded.push(await image(src));
 }
 const labels=two?(lesson?['Before','After']:[display(first),display(active)]):[n.naam];
 const panes=loaded.map((im,i)=>panel(main,labels[i]));
 const box=two?group.boxes[active]?.[n.id||v.thing.id]:null;
 v.seconds=2;v.unit='';v.hi=1;
 if(two){
   panes[0].stat.textContent=first===current?'Current':'Compare';
   panes[1].stat.textContent=active===current?'Current':lesson?'Result':'Selected';
   v.photo={world:n.photo,name:active};
 }else v.manual=true;
 if(lesson){res.append(note);res.classList.add('breading');}
 else{
   res.append(el('span','btag',n.naam));
   for(const state of other){
     const b=button('btab',display(state),()=>v.changeState(state));
     b.setAttribute('aria-pressed',String(state===active));res.append(b);
   }
 }
 if(!two)v.controls.hidden=true;
 function render(p,im){
  const c=p.ctx();c.drawImage(im,0,0,100,56.25);return c;
 }
 return t=>{
   render(panes[0],loaded[0]);
   if(!two)return;
   const c=render(panes[1],loaded[t<.32?0:1]);
   const title=labels[t<.32?0:1];
   if(panes[1].cv.getAttribute('aria-label')!==title){
     panes[1].stat.parentElement.firstChild.nodeValue=title;
     panes[1].cv.setAttribute('aria-label',title);
   }
   panes[1].stat.textContent=t<.32?'':active===current?'Current':lesson?'Result':'Selected';
   if(box&&t>.33&&t<.94){
     const [x,y]=midpoint(box);
     const radius=Math.min(19,Math.max(6,Math.max(box[2]-box[0],(box[3]-box[1])*.5625)*.5));
     if(box[2]-box[0]<74)ring(c,[x,y*.5625],radius+.75*Math.sin(8*t),'#ffe684');
   }
 };
}
function trajectory(v){
 const {n,main,res}=v,tracks=n.samples,xs=tracks.map(t=>t[1]),ys=tracks.map(t=>t[n.col]);
 const xmin=Math.min(...xs),xmax=Math.max(...xs),min=Math.min(...ys),max=Math.max(...ys);
 const L=panel(main,n.naam),R=panel(main,['Time','Position','Velocity','Acceleration'][n.col]);
 const units=n.units,unit=[units.t||'s',units.x||'m',units.v||'m/s',units.a||'m/s²'][n.col];
 v.lo=tracks[0][0];v.hi=tracks.at(-1)[0];v.start=v.lo;v.seconds=v.a.kya==='dheere'?16:8;
 const x=a=>9+82*(a-xmin)/(xmax-xmin||1),y=a=>max===min?26:46-36*(a-min)/(max-min);
 const axis=t=>9+82*(t-v.lo)/(v.hi-v.lo);
 const val=el('b','');
 res.append(el('span','','Read at the same time'),val);
 return t=>{
   const d=tracks.findLast(z=>z[0]<=t)||tracks[0],l=L.ctx(),r=R.ctx();
   line(l,[7,34],[94,34],'#94b8ca');disc(l,x(d[1]),30,3.8,'#86edce');
   line(r,[8,7],[8,48],'#94b8ca');line(r,[8,48],[96,48],'#94b8ca');
   let prev=null;for(const z of tracks){if(z[0]>t)break;
    const curr=[axis(z[0]),y(z[n.col])];if(prev)line(r,prev,curr,'#f8bd6b',1);prev=curr;}
   if(prev)disc(r,...prev,1.7,'#fff');
   if(!v.quiet()){label(l,[9,42],fmt(xmin));label(l,[91,42],fmt(xmax));label(r,[86,54],'Time');}
   val.textContent=fmt(d[0])+' '+(units.t||'s')+' · '+fmt(d[n.col])+' '+unit;
 };
}

function dikhao(form,pack,host){
 const out=BIESamajh.apply(form,pack);
 if(!out.badlav[0].kis)return false;
 const a=out.badlav[0],n=out.nateeja,row=pack.rows.find(x=>x.action.kis===a.kis&&Object.keys(a).every(k=>x.action[k]===a[k]));
 const dlg=el('dialog','bview'),box=el('div','binner'),top=el('div','btop'),main=el('div','bpair'),res=el('div','bresult'),ctl=el('div','bctl');
 const h=el('div','btitle',row.label),slider=el('input',''),time=el('output',''),state=host.pause?.();
 let closed=false,run=false,last=0,draw=null,t=0,raf=0;
 const v={...host,line:out.kahan.n,pack,a,n,main,res,lo:0,hi:1,start:0,seconds:4,unit:' s',seek,quiet:()=>dlg.classList.contains('bquiet')};
 v.thing=pack.things.find(x=>x.kis===a.kis);
 v.controls=ctl;
 v.changeState=state=>{
   const act={...a,avastha:state};
   replace({...form,badlav:[act],check:false});
 };
 const toggle=button('bgo','Play',()=>{if(t>=v.hi)paint(v.lo);set(!run);});
 function set(on){
  run=on;last=performance.now();cancelAnimationFrame(raf);
  toggle.textContent=on?'Pause':t>=v.hi?'Replay':'Play';
  if(on&&!closed)raf=requestAnimationFrame(tick);
 }
 function paint(val){
  t=Math.min(v.hi,Math.max(v.lo,val));slider.value=String(t);
  time.textContent=v.unit?fmt(t)+v.unit:'';draw?.(t);
 }
 function seek(val){paint(val);set(false);}
 function tick(now){
  const dt=Math.min(.15,Math.max(0,(now-last)/1000));last=now;
  paint(t+(v.hi-v.lo)*dt/v.seconds);
  if(t>=v.hi)set(false);else if(run)raf=requestAnimationFrame(tick);
 }
 function resize(){if(draw)paint(t);}
 function keys(e){
  if(e.key==='Escape'){e.preventDefault();if(!follow.hidden){hideAsk();return;}close();}
  if(follow.hidden)e.stopPropagation();
 }
 function close(again=false){
  if(closed)return;closed=true;set(false);removeEventListener('resize',resize);
  removeEventListener('keydown',keys,true);dlg.close();dlg.remove();if(again!==true)host.restore?.(state);
 }
 async function start(){
  box.replaceChildren(top,main,ctl,res);
  try{
   const kind=pack.things.find(x=>x.kis===a.kis).kind;
   const drawFn=n.op||n.photo?picture:({ghatna:chain,gati:motion,trajectory,vastu:aperture,kit:parts})[kind];
   draw=await drawFn(v);
   if(closed)return;
   slider.min=v.lo;slider.max=v.hi;slider.step='any';slider.oninput=()=>seek(+slider.value);
   paint(v.start);set(!matchMedia('(prefers-reduced-motion: reduce)').matches&&!v.manual);
  }catch(err){console.error(err,err.stack);box.replaceChildren(top,el('p','','This visual is unavailable.'));}
 }
 const quiet=button('','Hide text',()=>{quiet.textContent=dlg.classList.toggle('bquiet')?'Show text':'Hide text';resize();});
 const follow=el('div','bfollow'),askForm=el('form',''),field=el('input',''),opts=el('div','bopts');
 let paused=false;
 function hideAsk(){follow.hidden=true;opts.replaceChildren();field.value='';if(paused)set(true);paused=false;}
 function replace(next){
   const photo=v.photo||null;close(true);
   return dikhao(next,pack,{...host,prevPhoto:photo});
 }
 function askAgain(){
   if(!follow.hidden)return;
   paused=run;set(false);field.placeholder='Ask about '+v.thing.label;field.setAttribute('aria-label','Next question');
   follow.hidden=false;dlg.scrollTop=0;field.focus();
 }
 field.maxLength=200;field.autocomplete='off';
 const submit=button('bgo','Ask',()=>{});submit.type='submit';
 askForm.append(field,submit,button('','Cancel',hideAsk));follow.append(askForm,opts);follow.hidden=true;
 follow.onkeydown=e=>e.stopPropagation();
 askForm.onsubmit=e=>{
   e.preventDefault();opts.replaceChildren();
   if(!field.value.trim())return;
   const context={...form.kahan,cheez:v.thing.id,cause:a.se||(a.kya==='band'?a.kis:undefined)};
   const f=BIESamajh.samjho(field.value.trim(),context,pack);
   if(f.choices){
     opts.append(el('span','','Which did you mean?'));
     for(const c of f.choices)opts.append(button('',c.label,()=>replace(c.form)));
   }else if(f.badlav[0].kya==='kuchh_nahi'){opts.append(el('span','','No checked answer yet. Try another question.'));field.select();}
   else replace(f);
 };
 top.append(button('','← Wapas',()=>close()),h,button('bask','Ask again',askAgain),quiet);box.append(top);dlg.append(box,follow);
 slider.type='range';slider.setAttribute('aria-label','Scrub the comparison');
 ctl.append(toggle,slider,time,button('','Reset',()=>seek(v.lo)));
 dlg.setAttribute('aria-label',row.label);(host.root||document.body).append(dlg);
 dlg.showModal();dlg.oncancel=e=>{e.preventDefault();close()};addEventListener('resize',resize);addEventListener('keydown',keys,true);
 if(form.check){
  const q=el('div','bconfirm');
  const prompt={band:'Which part will stop first?',value:'Will it come back down?',gino:'What do you expect to see?',tulna:'Where are you measuring from?',raasta:'Which way will it go?'};
  q.append(el('strong','',prompt[a.kya]||'What do you expect to change?'),el('div','','Make a prediction. Then check it.'),button('bgo','Test my idea',start));box.append(q);
 }else start();
 return {out,close,seek};
}
// Both tracks use the same time, scale and ground. The last sample is impact.
function motion(v){
 const {n,a,main,res}=v, tracks=[n.asli,n.badla||n.asli],peak=Math.max(...tracks.map(x=>x.ucchtam));
 const single=!n.badla,heights=a.kya==='tulna'||a.gun==='rise',vel=a.gun==='a'||a.gun==='v';
 const panes=tracks.map((d,i)=>panel(main,single?(heights?(i?'From roof':'From ground'):(i?'At the top':'Live flight')):d.naam,1.72));
 v.hi=Math.max(...tracks.map(x=>x.kab));v.seconds=a.kya==='dheere'?16:n.badla?10:6;
 const y=h=>51-42*h/peak;
 function state(d,t){
  const j=d.samples.findIndex(s=>s[0]>=t);
  if(j<0)return [0,0];
  if(!j)return d.samples[0].slice(1);
  const p=d.samples[j-1],q=d.samples[j],u=(t-p[0])/(q[0]-p[0]);
  return [p[1]+u*(q[1]-p[1]),p[2]+u*(q[2]-p[2])];
 }
 const detail=el('span',''),value=el('b','');
 res.append(detail,value);
 if(!n.badla)res.append(button('btab','At top',()=>v.seek(n.asli.top)),button('btab','Impact',()=>v.seek(n.asli.kab)));
 else for(const d of tracks)res.append(button('btab',d.naam+' peak',()=>v.seek(d.top)));
 function paint(p,d,i,t){
  const c=p.ctx(),atTop=single&&i&&!heights;
  const now=atTop?d.top:t,[h,s]=state(d,now),landed=now>d.kab;
  const color=i?'#ffc564':'#8de8cd',dark='#0a2030';
  const sky=c.createLinearGradient(0,0,0,52);sky.addColorStop(0,dark);sky.addColorStop(1,'#275268');
  c.fillStyle=sky;c.fillRect(0,0,100,59);
  const roof=y(d.x0),top=y(d.ucchtam),base=heights&&i?roof:51;
  c.fillStyle='#203a48';c.fillRect(4,roof,27,51-roof);line(c,[3,roof],[33,roof],'#becfd2',.8);
  for(let r=roof+2;r<49;r+=4)for(let j=7;j<29;j+=5){c.fillStyle='#63878f';c.fillRect(j,r,2.4,2);}
  line(c,[0,51],[100,51],'#87b8b3',1);
  c.setLineDash([1.5,1.6]);for(const yy of [roof,top])line(c,[32,yy],[92,yy],'#779aa7',.38);c.setLineDash([]);
  const x=40,Y=y(h);
  if(now>0&&!landed){
   for(let j=1;j<=10;j++)disc(c,x,y(state(d,Math.max(0,now-j*d.kab*.012))[0]),1.7-j*.12,color+'66');
  }
  const fill=c.createRadialGradient(x-1,Y-1,.1,x,Y,3.3);
  fill.addColorStop(0,'#fffaeb');fill.addColorStop(.48,color);fill.addColorStop(1,'#85501b');
  disc(c,x,Y,2.6,fill,'#fff',.35);
  if(!landed&&now<d.kab){
   if(Math.abs(s)>.03)arrow(c,[49,Y],[49,Y-Math.sign(s)*Math.min(12,Math.abs(s)*.48)],'#a9f7df');
   if(vel)arrow(c,[58,Y],[58,Y-Math.sign(d.a)*Math.min(10,Math.abs(d.a))],'#ffa692');
  }
  const maxMark=now>=d.top||atTop;
  line(c,[90,base],[90,top],color,.58);for(const yy of [base,top])line(c,[88,yy],[92,yy],color,.5);
  if(maxMark)ring(c,[x,top],3.6,color);
  p.stat.textContent=landed?'Landed':atTop?fmt(d.v)+' m/s':fmt(Math.max(0,h))+' m';
  if(!v.quiet()){
   label(c,[87,top-2],fmt(heights&&i?d.rise:d.ucchtam)+' m',4.6,color,'right');
   label(c,[5,roof-1.7],fmt(d.x0)+' m',3.7,'#e8f4f4','left');
   label(c,[4,56],fmt(d.v0)+' m/s',3.6,'#f1f7fb','left');
   label(c,[94,56],fmt(d.a)+' m/s²',3.6,'#f1f7fb','right');
  }
 }
 return t=>{
  tracks.forEach((d,i)=>paint(panes[i],d,i,t));
  if(n.badla){detail.textContent='Peak above ground';value.textContent=tracks.map(d=>d.naam+'  '+fmt(d.ucchtam)+' m').join('  /  ');}
  else if(vel){detail.textContent='At the turn';value.textContent='v = '+fmt(n.asli.v)+' m/s   ·   a = '+fmt(n.asli.a)+' m/s²';}
  else if(a.gun==='kab'||a.kya==='dheere'){detail.textContent='Launch → top → ground';value.textContent=fmt(n.asli.top)+' s up · '+fmt(n.asli.kab)+' s total';}
  else{detail.textContent='Roof + rise';value.textContent=fmt(n.asli.x0)+' m + '+fmt(n.asli.rise)+' m = '+fmt(n.asli.ucchtam)+' m';}
 };
}
function image(src){return new Promise((resolve,reject)=>{const im=new Image();im.onload=()=>resolve(im);im.onerror=reject;im.src=src;});}
// The aperture profile and the two walls are the card's, never inferred from the photograph.
async function aperture(v){
 const {n,a,main,res,pack}=v,info=pack.things.find(x=>x.kis===a.kis).window;
 const here=pack.things.find(x=>x.kis===a.kis).lines.includes(v.line);
 const [im,photo]=await Promise.all([image(info.image),here&&v.shot?.img?image(v.shot.img):null]);
 const panes=[panel(main,photo?'Model detail':'Original'),panel(main,n.naam+' · detail')];
 const [start,end]=n.opening;
 v.seconds=3;v.unit='';res.append(el('span','','Model inset · opening'),el('b','',fmt(start*100)+'% → '+fmt(end*100)+'%'));
 // A card profile row is [y, left wall x, right wall x], all normalized.
 // Match the player's card on a CPU canvas as well as on WebGL devices.
 const profile=info.profile;
 function pore(c,open){
  const w=im.width,h=im.height,dw=c.canvas.width,dh=c.canvas.height;
  let j=1;c.save();c.resetTransform();c.drawImage(im,0,0,dw,dh);
  for(let i=0;i<dh;i++){
   const y=(i+.5)/dh;
   if(y<profile[0][0]||y>profile[profile.length-1][0])continue;
   while(j<profile.length-1&&profile[j][0]<y)j++;
   const u=profile[j-1],z=profile[j],f=(y-u[0])/(z[0]-u[0]);
   const lo=(u[1]+f*(z[1]-u[1])),hi=(u[2]+f*(z[2]-u[2])),shift=(hi-lo)*(1-open)*.5;
   const left=(lo+shift)*dw,right=(hi-shift)*dw,sy=i*h/dh,sh=h/dh;
   const m=Math.min(info.reach,lo,1-hi);
   c.drawImage(im,(lo-m)*w,sy,m*w,sh,(lo-m)*dw,i,(m+shift)*dw+.5,1);
   if(right>left)c.drawImage(im,lo*w,sy,(hi-lo)*w,sh,left,i,right-left,1);
   c.drawImage(im,hi*w,sy,m*w,sh,right-.5,i,(m+shift)*dw+.5,1);
  }
  c.restore();
 }
 function original(){
  const c=panes[0].ctx();
  if(!photo)c.drawImage(im,0,0,100,56.25);
  else{
   c.drawImage(photo,0,0,100,56.25);
   c.fillStyle='#04232b8a';c.fillRect(0,0,100,56.25);
   c.drawImage(im,24,7,72,40.5);c.strokeStyle='#b3ffdc';c.lineWidth=.6;c.strokeRect(24,7,72,40.5);
  }
  panes[0].stat.textContent=fmt(start*100)+'%';
 }
 let old=0;
 return t=>{
  if(old!==panes[0].cv.clientWidth){original();old=panes[0].cv.clientWidth;}
  const open=start+(end-start)*t*t*(3-2*t);
  const c=panes[1].ctx();pore(c,open);
  panes[1].stat.textContent=fmt(open*100)+'%';
  if(t<.98&&end!==start){
   const z=(end<start?1:-1);
   for(const s of [-1,1])arrow(c,[50+s*(10+z*4),28],[50+s*(10-z*4),28],'#fdf5a9');
  }
 };
}
// Rigid yaw of a linear model. Orthographic projection, far atoms painted first.
function parts(v){
 const {a,n,pack,main,res}=v,x=pack.things.find(x=>x.kis===a.kis),geo=x.geometry,turn=a.kya==='andar';
 const atoms=geo.parts.filter(r=>r[0]==='a').map(([,id,x,y,r],i)=>({i,id,x,y,r}));
 const size=Math.min(43/Math.max(...atoms.map(o=>Math.abs(o.x)+o.r)),23/Math.max(...atoms.map(o=>Math.abs(o.y)+o.r)));
 v.hi=turn?180:1;v.unit=turn?'°':'';v.seconds=turn?8:3;
 main.className='bsolo';const p=panel(main,turn?'Drag to turn':'Count the marked atoms');
 const stat=el('b','');res.append(el('span','',turn?'End view hides atoms.':n.naam),stat);
 if(turn){
  for(const [l,ang] of [['End',0],['Side',90],['Other end',180]])res.append(button('btab',l,()=>v.seek(ang)));
  const drag=e=>{const b=p.cv.getBoundingClientRect();v.seek((e.clientX-b.left)/b.width*180);};
  p.cv.onpointerdown=e=>{if(e.pointerId)p.cv.setPointerCapture(e.pointerId);drag(e);};
  p.cv.onpointermove=e=>{if(e.buttons)drag(e);};
 }
 return t=>{
  const c=p.ctx(),theta=(turn?t:90)*Math.PI/180,pt=(x,y)=>[50+size*x*Math.sin(theta),28-size*y];
  const glow=c.createRadialGradient(50,28,2,50,28,49);glow.addColorStop(0,'#29485b');glow.addColorStop(1,'#0d2231');
  c.fillStyle=glow;c.fillRect(0,0,100,57);
  for(const [k,x,y,z,w] of geo.parts)if(k==='b')line(c,pt(x,y),pt(z,w),'#8098a7',2.1);
  let count=0;
  for(const o of atoms.map(o=>({...o,z:o.x*Math.cos(theta)})).sort((a,b)=>a.z-b.z)){
   const [x,y]=pt(o.x,o.y),r=o.r*size,colors=geo.colors[o.id],gradient=c.createRadialGradient(x-r*.35,y-r*.42,r*.03,x,y,r);
   colors.forEach((col,i)=>gradient.addColorStop(i/(colors.length-1),col));disc(c,x,y,r,gradient,'#d5e5ed55',.2);
   const idx=n.indices.indexOf(o.i);
   if(!turn&&idx>=0&&t*n.count>=idx){count++;ring(c,[x,y],r+.8,'#ffe494');}
   if(!v.quiet()&&(turn||idx>=0)&&r>1.8)label(c,[x,y+r*.23],o.id,Math.min(5,r*.95));
  }
  p.stat.textContent=turn?(Math.abs(Math.sin(theta))<.1?'End view':Math.abs(Math.cos(theta))<.1?'Side view':'Turning'):String(count);
  stat.textContent=((turn&&Math.abs(Math.sin(theta))>.82)||(!turn&&t>.97))?n.count+' '+(n.element||'')+' '+(n.count===1?'atom':'atoms'):'';
 };
}

window.BIEBadlav={dikhao};
})();
