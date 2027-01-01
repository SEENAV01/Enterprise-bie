// The tutor's layer on a film (bie/brain/tutor.py, NIYAM TG-224): a touch stops the film, the thing under the finger is ringed, its questions stand beside the picture,
// an answer can be seen on the line of the film that showed it, and "Continue" goes on from the line where the learner stopped. The film's own code and data are not touched.
(()=>{'use strict';
const D=JSON.parse(document.getElementById('bie-tutor').textContent);
const other=D.host;
if(!other&&(typeof F==='undefined'||!F||typeof lineOf!=='function'||(typeof VIEW_MODE!=='undefined'&&VIEW_MODE)))return;
const $=id=>document.getElementById(id),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
const css=document.createElement('style');css.textContent=`
.tutor{position:fixed;z-index:38;right:max(12px,env(safe-area-inset-right));top:max(12px,env(safe-area-inset-top));bottom:max(12px,env(safe-area-inset-bottom));width:min(40vw,420px);display:flex;flex-direction:column;background:#fffdf6;color:#1d1a12;border-radius:16px;box-shadow:0 18px 60px rgba(0,0,0,.55);font-size:clamp(.95rem,1.35vw,1.1rem);line-height:1.45}
.tutor[hidden]{display:none}.tutor .tchal{flex:1;overflow:auto;padding:14px 16px}.tutor h2{margin:0 0 8px;font-size:1.15em}.tutor h3{margin:14px 0 4px;font-size:1em;color:#0d5a5e}.tutor p{margin:0 0 8px}
.tutor button{font:inherit;cursor:pointer;min-height:44px;border-radius:12px;border:1px solid #cfc7ad;background:#fff;color:inherit;padding:8px 12px;text-align:left}.tutor button:focus-visible{outline:3px solid #0d5a5e;outline-offset:2px}
.tutor .tq{display:block;width:100%;margin:0 0 8px}.tutor .tchip{margin:0 6px 6px 0}.tutor .tchip[aria-pressed=true]{background:#0d5a5e;color:#fff;border-color:#0d5a5e}
.tutor .tneeche{padding:10px 16px;border-top:1px solid #e6dfc8}.tutor .tneeche button{width:100%;background:#0d5a5e;color:#fff;border:0;text-align:center;font-weight:600}
.tutor .tform{display:flex;gap:8px;margin:12px 0}.tutor .tform input{flex:1;min-width:0;min-height:44px;font:inherit;border:1px solid #cfc7ad;border-radius:12px;padding:8px 12px;background:#fff;color:inherit}.tutor .tform button{background:#0d5a5e;color:#fff;border:0}
.tutor .tsach{border-left:4px solid #0d5a5e;padding-left:10px}.tutor .tchhota{color:#6b6450;font-size:.9em}
.tring{position:fixed;z-index:37;pointer-events:none;border:4px solid #ffcf4a;border-radius:14px;box-shadow:0 0 0 3px rgba(0,0,0,.35)}.tring[hidden]{display:none}
.stage{cursor:pointer}@media(min-aspect-ratio:1/1) and (min-height:541px){.film.tkhula:not(:fullscreen){max-width:min(1100px,calc(100vw - min(40vw,420px) - 32px));margin-left:max(8px,calc((100vw - min(40vw,420px) - 32px - 1100px)/2))}}
.tutor.tbaayein{right:auto;left:max(12px,env(safe-area-inset-left))}@media(max-aspect-ratio:1/1){.tutor,.tutor.tbaayein{left:max(8px,env(safe-area-inset-left));right:max(8px,env(safe-area-inset-right));top:auto;width:auto;height:min(54vh,520px)}}`;
document.head.appendChild(css);
const box=el('div','tutor');box.hidden=true;box.setAttribute('role','dialog');box.setAttribute('aria-label','Ask about the film');const chal=el('div','tchal'),foot=el('div','tneeche'),film=other?document.body:document.querySelector('.film');box.append(chal,foot);film.appendChild(box);      // inside the film's own frame: on a full screen nothing else is seen
const ring=el('div','tring');ring.hidden=true;film.appendChild(ring);
const ask=el('button','','Ask');if(other){
  ask.id='liveAsk';ask.style.cssText='position:fixed;z-index:36;right:12px;top:64px;border:1px solid #7acab9;background:#063e47;color:white;padding:10px 16px;border-radius:22px;min-height:44px;font:600 16px system-ui';
  film.append(ask);
}else{ask.id='poochho';$('again').after(ask);}
let here=null,pick='',back=null;
const C=Object.fromEntries(D.cheez.map(c=>[c.id,c])),S=Object.fromEntries(D.sawaal.map(q=>[q.id,q]));
const live=D.badlav;
function spots(n){
  if(other)return {};
  const out={...D.kahan[D.duniya[n]]},w=$('world'),r=w.getBoundingClientRect();
  const photo=live?.photos?.[D.duniya[n]];
  if(photo){
    const states=photo.timeline[n]||[];
    let state=states.at(-1);
    if(typeof clip!=='undefined'&&clip?.ims?.length&&states.length){
      const ix=Math.min(states.length-1,Math.max(0,Math.floor((performance.now()-clip.t0)*clip.fps/1000)));
      state=states[ix];
    }
    Object.assign(out,photo.boxes[state]||{});
  }
  for(const c of D.cheez)if(c.vastu&&typeof TH!=='undefined'){
    const it=TH?.items[c.vastu],b=it?.g?.getBoundingClientRect();
    delete out[c.id];
    if(b&&it.now.dikhe!==0&&b.width&&b.height)out[c.id]=[(b.left-r.left)*100/r.width,(b.top-r.top)*100/r.height,(b.right-r.left)*100/r.width,(b.bottom-r.top)*100/r.height];
  }
  if(live?.chain&&typeof GH!=='undefined'&&GH?.G){
    const g=GH.G,v=g.nazarAb();
    if(v){const at=g.duniya(GH.f||0),K=g.kaal(at.r);
      for(const x of live.things)if(x.part){
        const b=g.M.box(x.part,K,at.t);
        if(b)out[x.id]=b.map((z,i)=>50+(z-(i%2?v.y:v.x))*v.k*100/(i%2?w.clientHeight:w.clientWidth));
      }
    }
  }
  return out;
}
let ungli=null;const dibbe=b=>b?Array.isArray(b[0])?b:[b]:[];      // a thing may stand in several places; the one nearest the finger is ringed
const paasKa=b=>dibbe(b).slice().sort((p,q)=>ungli?Math.hypot(ungli[0]-(p[0]+p[2])/2,ungli[1]-(p[1]+p[3])/2)-Math.hypot(ungli[0]-(q[0]+q[2])/2,ungli[1]-(q[1]+q[3])/2):0)[0];
// the things of this line first, then those that stand on its picture and were spoken of before; nothing that is still to come
const cheezein=n=>{const at=spots(n),now=D.cheez.filter(c=>c.lines.includes(n)),seen=D.cheez.filter(c=>!now.includes(c)&&at[c.id]&&(c.lines[0]<=n||live?.things.some(x=>x.id===c.id)));return[...now,...seen].slice(0,D.kitni);};
// what the film has told, and what it comes to within three lines: who stops there asks just that
const sawaal=(n,id)=>D.sawaal.filter(q=>q.n<=n+D.aage&&(!id||C[id].sawaal.includes(q.id))).sort((a,b)=>Math.abs(n-a.n)-Math.abs(n-b.n));
function khol(on){box.hidden=!on;if(!on)ring.hidden=true;film.classList.toggle('tkhula',on);dispatchEvent(new Event('resize'));}      // the picture makes room, and its words with it
function gol(){if(other)return;const b=here&&pick&&paasKa(spots(here.n)[pick]);if(!b){ring.hidden=true;box.classList.remove('tbaayein');return;}const r=$('world').getBoundingClientRect(),v=$('stage').getBoundingClientRect(),x0=Math.max(v.left,r.left+r.width*b[0]/100),y0=Math.max(v.top,r.top+r.height*b[1]/100),x1=Math.min(v.right,r.left+r.width*b[2]/100),y1=Math.min(v.bottom,r.top+r.height*b[3]/100);
  const bada=!!document.fullscreenElement||innerWidth>innerHeight&&(r.right>innerWidth-60||live&&innerHeight<=540);box.classList.toggle('tbaayein',bada&&(x0+x1)/2>innerWidth*.56);      // the panel is never on the thing it speaks of
  ring.hidden=x1-x0<8||y1-y0<8;Object.assign(ring.style,{left:x0+'px',top:y0+'px',width:x1-x0+'px',height:y1-y0+'px'});}
function kaunsi(x,y){const r=$('world').getBoundingClientRect(),px=(x-r.left)/r.width*100,py=(y-r.top)/r.height*100,at=spots(here.n);let best='',size=1e9;ungli=[px,py];
  if(live?.chain&&typeof GH!=='undefined'&&GH?.G){
    const w=$('world'),f=GH.G.chhua(px*w.clientWidth/100,py*w.clientHeight/100,GH.f||0,live.things.map(t=>t.part).filter(Boolean));
    if(f)return live.things.find(t=>t.part===f).id;
  }
  for(const c of live?D.cheez:cheezein(here.n))for(const b of dibbe(at[c.id])){if(px<b[0]-2||px>b[2]+2||py<b[1]-3||py>b[3]+3)continue;const a=(live?.things.some(o=>o.id===c.id)?.05:1)*(b[2]-b[0])*(b[3]-b[1])*(1+Math.hypot(px-(b[0]+b[2])/2,(py-(b[1]+b[3])/2)*.5625)/20);if(a<size){size=a;best=c.id;}}return best;}
// --- a doubt in the learner's own words: which of the questions that are ready is it? Code alone; where it is not sure it asks "do you mean", and never answers another question than the one chosen
const PUR=new Set('hai hain ho hota hoti hote tha thi the ka ki ke ko se mein me mai par pe aur ya to toh bhi hi yeh ye woh wo voh is us iska uska apna ek do kuch kuchh kar karta karti karte kare raha rahi rahe gaya gayi gaye jata jati jate jaata jaati jaate jaye jaaye sir bhai please batao bataiye samajh samjha aaya aya a an the is are was were does do did of to in on it its this that and or for with what why how where which when who'.split(' '));
const KISM=[['kyun_nahi',/\bky[uo]+n?\b.*\bna?hi+n?\b|\bna?hi+n?\b.*\bky[uo]+n?\b|\bwhy\b.*\b(not|n.t|no)\b/],['agar_na',/\b(agar|yadi|if)\b|\bke bina\b|\bwithout\b|\bna ho\b/],['farak',/\b(fa?ra?[kq]|antar|alag|differen\w*|ek jais\w*|same)\b/],['number',/\b(kitn[aei]|kitne|how (many|much)|number)\b/],['kahan_se',/\bkaha+n? se\b|\bwhere\b.*\bfrom\b/],['kahan_gaya',/\bkaha+n?\b|\bwhere\b/],['kyun',/\bky[uo]+n?\b|\bkis ?liye\b|\bwhy\b/],['shabd',/\b(matlab|mtlb|meaning|mean|means|kise kehte)\b/],['kya',/\b(kya|what|kaam|kaun)\b/]];
const dhaacha=w=>w.normalize('NFC').toLowerCase().replace(/[₀-₉]/g,c=>'₀₁₂₃₄₅₆₇₈₉'.indexOf(c)).replace(/aa/g,'a').replace(/ee|ii/g,'i').replace(/oo/g,'u').replace(/ph/g,'f').replace(/w/g,'v').replace(/z/g,'j').replace(/(.)\1+/g,'$1').replace(/(?<=[a-z]{3})(on|en|yan|yon|es|s|a|e|i|o)$/,'');
const shabd=t=>(String(t||'').toLowerCase().match(/[\p{L}\p{M}\p{N}₀-₉]+/gu)||[]).filter(w=>!PUR.has(w)&&(w.length>1||/[^a-z]/.test(w))).map(dhaacha);
function paas(a,b){if(a===b)return 1;const n=Math.min(a.length,b.length);if(n<4||Math.abs(a.length-b.length)>1)return 0;let i=0;while(i<n&&a[i]===b[i])i++;let j=0;while(j<n-i&&a[a.length-1-j]===b[b.length-1-j])j++;return Math.max(a.length,b.length)-i-j<=1?.8:0;}
const MIL=D.sawaal.map(q=>({q,w:[...new Set(shabd(q.milan||q.q))]})),KITNE=w=>MIL.filter(m=>m.w.some(x=>paas(w,x))).length;
function milao(text,change=false){
  if(change&&live)return BIESamajh.samjho(text,{jagah:other||'film',film:live.film,n:here?.n||(other?hostIndex():lineOf(si,ki)),cheez:pick},live);
  const ws=[...new Set(shabd(text))].filter(w=>!/^(q|k[vy]u?n?|kyo|kya|kais|kaha?n?|kidhar|kitn?|kaun|na?h|agar|matlab|bina|hov?|mani?|much)$/.test(w)),ask=(KISM.find(k=>k[1].test(' '+String(text).toLowerCase()+' '))||[''])[0],n=here?here.n:1e9;if(!ws.length&&!pick)return [];
  const bhaar=w=>{const k=KITNE(w);return k?Math.log(1+D.sawaal.length/k):1.2;},whole=ws.reduce((s,w)=>s+bhaar(w),0)||1;
  return MIL.map(m=>{let s=ws.reduce((t,w)=>t+bhaar(w)*Math.max(0,...m.w.map(x=>paas(w,x))),0)/whole;if(pick&&C[pick].sawaal.includes(m.q.id))s+=ws.length?.15:.5;const kind=m.q.kism===ask||ask==='kyun'&&m.q.kism==='doubt';if(s>0)s+=kind?.3:0;if(m.q.n>n+D.aage)s-=.2;return {q:m.q,s};}).filter(x=>x.s>=.55).sort((a,b)=>b.s-a.s).filter((x,i,a)=>x.s>=a[0].s-.35).slice(0,3);}
const YAAD='bie-doubts';function likho(text){try{const a=JSON.parse(localStorage.getItem(YAAD)||'[]');a.push({q:text,n:here&&here.n,cheez:pick,at:new Date().toISOString(),film:(F&&F.title)||''});localStorage.setItem(YAAD,JSON.stringify(a.slice(-200)));return true;}catch(e){return false;}}
function badlo(f){
  if(f.choices){
    chal.replaceChildren(btn('← Back','tchip',shuru),el('h2','','Which did you mean?'));
    for(const o of f.choices)chal.append(btn(o.label,'tq',()=>badlo(o.form)));
  }else if(f.badlav[0].kya==='kuchh_nahi'){
    chal.replaceChildren(btn('← Back','tchip',shuru),el('p','','No checked answer yet.'));
  }else{
    const snap={...here};khol(false);
    const source=other?hostFilm():F;
    BIEBadlav.dikhao(f,live,{film:source,root:film,shot:source.shots[snap.i],restore:()=>{if(other)release();here=null;pick='';ask.focus({preventScroll:true});}});
  }
  chal.scrollTop=0;
}
function apna(text){if(live)return badlo(milao(text,true));const got=milao(text);chal.replaceChildren(btn('← Back','tchip',shuru),el('p','tchhota','You asked: “'+text+'”'));if(got.length){chal.append(el('h2','','Do you mean this?'));got.forEach(x=>chal.append(btn(x.q.kism==='galat'?'Is this true? “'+x.q.q+'”':x.q.q,'tq',()=>jawab(x.q))));chal.append(btn('None of these','tq',()=>naya(text)));}else naya(text);chal.scrollTop=0;}
function naya(text){const kept=likho(text);chal.replaceChildren(btn('← Back','tchip',shuru),el('p','tchhota','You asked: “'+text+'”'),el('p','','No checked answer to this is ready yet.'+(kept?' Your question is kept on this device.':'')),btn('Show this line again','tq',()=>ekLine(here.n,shuru)));}
// one line of the film again, by the film's own player; then the panel as it was
function ekLine(n,then){const at=atLine(n);if(!at)return;const keep=F.hissa;khol(false);back=()=>{F.hissa=keep;const h=here;show(h.i,h.k);khol(true);then&&then();gol();};
  F.hissa=[n];BIEVoice.unlock();playing=true;$('play').innerHTML='&#10074;&#10074; Rokiye';show(at[0],at[1]);}
if(!other&&!live){const ruk=stop;stop=function(){ruk();if(back){const b=back;back=null;b();}};}
function btn(text,cls,go){const b=el('button',cls,text);b.type='button';b.onclick=go;return b;}
function shuru(){chal.replaceChildren(el('h2','','What do you want to ask?'));const row=el('div'),its=cheezein(here.n);
  its.forEach(c=>{const b=btn(c.naam,'tchip',()=>{pick=pick===c.id?'':c.id;shuru();});b.setAttribute('aria-pressed',String(pick===c.id));row.append(b);});chal.append(row);
  const form=el('form','tform'),inp=el('input');inp.type='text';inp.id='tapna';inp.placeholder='Type your own doubt';inp.setAttribute('aria-label','Type your own doubt');inp.autocomplete='off';const bhejo=el('button','','Ask');bhejo.type='submit';form.append(inp,bhejo);form.onsubmit=e=>{e.preventDefault();const t=inp.value.trim();if(t)apna(t.slice(0,200));};
  if(live){
    const resolved=live.things.find(x=>x.id===pick||x.host===pick);
    chal.replaceChildren(el('h2','',resolved?'Ask about '+resolved.label:'Try a change'),form);
    for(const t of live.tips)chal.append(btn(t,'tq ttip',()=>apna(t)));
    const opts=el('div');for(const x of live.things){
      const b=btn(x.label,'tchip',()=>{pick=pick===x.id?'':x.id;shuru()});
      b.setAttribute('aria-pressed',String(pick===x.id));opts.append(b);
    }
    chal.append(opts);
    const old=sawaal(here.n,pick).filter(q=>q.kism!=='galat'&&q.kism!=='agar_na'&&q.kism!=='farak'&&q.kism!=='number').slice(0,4);
    if(old.length){
      const extra=el('details');extra.append(el('summary','','From this lesson'));
      for(const q of old)extra.append(btn(q.q,'tq',()=>jawab(q)));
      chal.append(extra);
    }
    chal.scrollTop=0;gol();return;
  }
  const c=C[pick];
  const qs=sawaal(here.n,pick).slice(0,5);if(qs.length){chal.append(el('h3','',c?c.naam:'About what was just said'));qs.forEach(q=>chal.append(btn(q.kism==='galat'?'Is this true? “'+q.q+'”':q.q,'tq',()=>jawab(q))));}
  else if(c)chal.append(el('p','tchhota','No question about '+c.naam+' is ready up to this line.'));
  chal.append(form,el('h3','','In the film'),btn('Show this line again','tq',()=>ekLine(here.n,shuru)));
  if(c&&c.lines[0]<here.n)chal.append(btn('Where did we first see this?','tq',()=>ekLine(c.lines[0],shuru)));
  chal.scrollTop=0;gol();}
function jawab(q){chal.replaceChildren(btn('← Back','tchip',shuru),el('h2','',q.kism==='galat'?'Is this true? “'+q.q+'”':q.q));
  if(live)chal.append(el('p','tchhota','Lesson explanation only · no model change.'));
  if(here&&q.n>here.n)chal.append(el('p','tchhota','The film comes to this in a moment.'));
  if(q.lagta){chal.append(el('h3','','Why it seems so'),el('p','',q.lagta));chal.append(el('h3','','What is so'));}
  const a=el('div','tsach');q.a.forEach(t=>a.append(el('p','',t)));chal.append(a);
  if(q.n&&!live)chal.append(btn('See it in the film','tq',()=>ekLine(q.n,()=>jawab(q))));
  if(q.aur)chal.append(btn('One step deeper: '+q.aur.q,'tq',e=>{const d=el('div');d.append(el('h3','',q.aur.q));const p=el('div','tsach');q.aur.a.forEach(t=>p.append(el('p','',t)));d.append(p);e.currentTarget.replaceWith(d);}));chal.scrollTop=0;}
// Hold the diagram's independent tween clock, too. stop() alone only freezes its bar.
let held=null;
function hostIndex(){return 1+(other==='notes'?PANNA.at():KHEL.state().at);}
function hostFilm(){
  if(other==='game'){
    const g=KHEL.steps[KHEL.state().at].g;
    return {shots:[{ghatna:{g},img:PACK.tasveer[g.manch.tasveer]}],ghatna_kit:PACK.kit,ghatna_saaman:PACK.saaman};
  }
  if(!GD)return {shots:[]};
  const g=GD.khel;
  return {shots:[{ghatna:{g},img:GD.tasveer[g.manch.tasveer]}],ghatna_kit:GD.kit,ghatna_saaman:GD.saaman};
}
function hold(){
  if(!live||held)return;
  if(other){
    if(other==='game'){held=()=>{};return;}
    const state=GS,was=state?.se,then=performance.now();
    if(state)state.se=null;
    held=()=>{if(state&&state===GS&&was!=null)state.se=was+performance.now()-then;};
    return;
  }
  const at=performance.now(),resume=[];
  if(typeof GH!=='undefined'&&GH&&GH.f!=null)GH.held=GH.f;
  // Recent players capture their steps in a table. Keep its original function identities.
  if(typeof KADAM!=='undefined'&&Array.isArray(KADAM)&&!Object.isFrozen(KADAM)){
    const prev=KADAM.slice(),scene=typeof clip!=='undefined'?clip:null;
    KADAM.splice(0,KADAM.length);
    resume.push(dt=>{KADAM.splice(0,KADAM.length,...prev);if(scene)scene.t0+=dt;});
  }
  if(typeof camStep==='function'&&typeof cam!=='undefined'){
    const step=camStep;
    camStep=()=>{};
    resume.push(dt=>{cam.t0+=dt;cam.ab=performance.now();camStep=step;});
  }
  if(typeof TH!=='undefined'&&TH&&typeof thingsStep==='function'){
    const orig=thingsStep,which=TH;
    thingsStep=now=>{if(TH!==which)orig(now);};
    resume.push(dt=>{thingsStep=orig;
      which.t0+=dt;
      for(const it of which.order){
        for(const tw of Object.values(it.tw))tw.t0+=dt;
        if(it.phir!=null)it.phir+=dt;
        if(it.pop)it.pop.t0+=dt;
      }
    });
  }
  if(typeof tick==='function'&&typeof actors!=='undefined'&&actors.length){
    const frame=tick,paused=actors.slice();
    tick=()=>frame(at);
    resume.push(dt=>{tick=frame;for(const it of paused){it.born+=dt;if(it.until)it.until+=dt;}});
  }
  const animations=$('stage').getAnimations?.({subtree:true}).filter(x=>x.playState==='running')||[];
  animations.forEach(x=>x.pause());
  held=()=>{const dt=performance.now()-at;resume.forEach(fn=>fn(dt));animations.forEach(x=>x.play());};
}
function release(){held?.();held=null;}
function kholo(x,y){
  if(other){
    hold();here={n:hostIndex(),i:0};pick=C[x]?x:'';
    khol(true);shuru();return;
  }
  if(playing)stop();hold();here={i:si,k:ki,n:lineOf(si,ki)};pick=x==null?'':kaunsi(x,y);khol(true);shuru();}
function band(go){if(other||go)release();khol(false);pick='';if(here){const h=here;here=null;if(!live)show(h.i,h.k);if(go&&!playing)$('play').click();}}
if(live)foot.append(btn('← Wapas','',()=>band(false)));
else foot.append(btn('Continue the film','',()=>band(true)));
ask.onclick=()=>kholo();
if(live&&!other){
  for(const id of ['again','bar','play'])$(id)?.addEventListener('click',()=>{release();khol(false);here=null;pick='';},true);
  const display=show;
  show=function(...args){release();return display(...args);};
}
// a touch on the picture; not a drag, not one of the film's own buttons, and not the touch that only wakes the controls
if(!other){
let down=null;$('stage').addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY,film.classList.contains('calm')];},true);
$('stage').addEventListener('click',e=>{if(!down||e.target.closest('button')||Math.hypot(e.clientX-down[0],e.clientY-down[1])>12)return;if(box.hidden){if(!live&&!playing&&!here&&$('barfill')&&!BIEFilm.events.length)return;kholo(e.clientX,e.clientY);}else{pick=kaunsi(e.clientX,e.clientY);shuru();}});
}
box.addEventListener('keydown',e=>{if(e.key!=='Escape')e.stopPropagation();});addEventListener('resize',gol);addEventListener('keydown',e=>{if(e.key==='Escape'&&!box.hidden)band(false);});
if(!other&&!live)$('play').addEventListener('click',()=>{if(!box.hidden){release();khol(false);here=null;}});
window.BIETutor={data:D,held:()=>!!held,state:()=>({open:!box.hidden,here,pick,ring:!ring.hidden,buttons:[...box.querySelectorAll('button')].map(b=>b.textContent)}),kholo,spots,samjho:t=>milao(t,true),poochho:t=>{if(!here)kholo();apna(t);},milao:t=>milao(t).map(x=>[x.q.id,+x.s.toFixed(2)])};
})();
