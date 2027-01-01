// The tutor's layer on a film (bie/brain/tutor.py, NIYAM TG-224): a touch stops the film, the thing under the finger is ringed, its questions stand beside the picture,
// an answer can be seen on the line of the film that showed it, and "Continue" goes on from the line where the learner stopped. The film's own code and data are not touched.
(()=>{'use strict';
const D=JSON.parse(document.getElementById('bie-tutor').textContent);
if(typeof F==='undefined'||!F||typeof lineOf!=='function'||(typeof VIEW_MODE!=='undefined'&&VIEW_MODE))return;
const $=id=>document.getElementById(id),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;};
const css=document.createElement('style');css.textContent=`
.tutor{position:fixed;z-index:38;right:max(12px,env(safe-area-inset-right));top:max(12px,env(safe-area-inset-top));bottom:max(12px,env(safe-area-inset-bottom));width:min(40vw,420px);display:flex;flex-direction:column;background:#fffdf6;color:#1d1a12;border-radius:16px;box-shadow:0 18px 60px rgba(0,0,0,.55);font-size:clamp(.95rem,1.35vw,1.1rem);line-height:1.45}
.tutor[hidden]{display:none}.tutor .tchal{flex:1;overflow:auto;padding:14px 16px}.tutor h2{margin:0 0 8px;font-size:1.15em}.tutor h3{margin:14px 0 4px;font-size:1em;color:#0d5a5e}.tutor p{margin:0 0 8px}
.tutor button{font:inherit;cursor:pointer;min-height:44px;border-radius:12px;border:1px solid #cfc7ad;background:#fff;color:inherit;padding:8px 12px;text-align:left}.tutor button:focus-visible{outline:3px solid #0d5a5e;outline-offset:2px}
.tutor .tq{display:block;width:100%;margin:0 0 8px}.tutor .tchip{margin:0 6px 6px 0}.tutor .tchip[aria-pressed=true]{background:#0d5a5e;color:#fff;border-color:#0d5a5e}
.tutor .tneeche{padding:10px 16px;border-top:1px solid #e6dfc8}.tutor .tneeche button{width:100%;background:#0d5a5e;color:#fff;border:0;text-align:center;font-weight:600}
.tutor .tsach{border-left:4px solid #0d5a5e;padding-left:10px}.tutor .tchhota{color:#6b6450;font-size:.9em}
.tring{position:fixed;z-index:37;pointer-events:none;border:4px solid #ffcf4a;border-radius:14px;box-shadow:0 0 0 3px rgba(0,0,0,.35)}.tring[hidden]{display:none}
.stage{cursor:pointer}@media(min-aspect-ratio:1/1) and (min-height:541px){.film.tkhula:not(:fullscreen){max-width:min(1100px,calc(100vw - min(40vw,420px) - 32px));margin-left:max(8px,calc((100vw - min(40vw,420px) - 32px - 1100px)/2))}}
.tutor.tbaayein{right:auto;left:max(12px,env(safe-area-inset-left))}@media(max-aspect-ratio:1/1){.tutor,.tutor.tbaayein{left:max(8px,env(safe-area-inset-left));right:max(8px,env(safe-area-inset-right));top:auto;width:auto;height:min(54vh,520px)}}`;
document.head.appendChild(css);
const box=el('div','tutor');box.hidden=true;box.setAttribute('role','dialog');box.setAttribute('aria-label','Ask about the film');const chal=el('div','tchal'),foot=el('div','tneeche'),film=document.querySelector('.film');box.append(chal,foot);film.appendChild(box);      // inside the film's own frame: on a full screen nothing else is seen
const ring=el('div','tring');ring.hidden=true;film.appendChild(ring);
const ask=el('button','','Ask');ask.id='poochho';$('again').after(ask);
let here=null,pick='',back=null;
const C=Object.fromEntries(D.cheez.map(c=>[c.id,c])),S=Object.fromEntries(D.sawaal.map(q=>[q.id,q]));
const spots=n=>D.kahan[D.duniya[n]]||{};
// the things of this line first, then those that stand on its picture and were spoken of before; nothing that is still to come
const cheezein=n=>{const now=D.cheez.filter(c=>c.lines.includes(n)),seen=D.cheez.filter(c=>!now.includes(c)&&spots(n)[c.id]&&c.lines[0]<=n);return[...now,...seen].slice(0,D.kitni);};
// what the film has told, and what it comes to within three lines: who stops there asks just that
const sawaal=(n,id)=>D.sawaal.filter(q=>q.n<=n+D.aage&&(!id||C[id].sawaal.includes(q.id))).sort((a,b)=>Math.abs(n-a.n)-Math.abs(n-b.n));
function khol(on){box.hidden=!on;if(!on)ring.hidden=true;film.classList.toggle('tkhula',on);dispatchEvent(new Event('resize'));}      // the picture makes room, and its words with it
function gol(){const b=here&&pick&&spots(here.n)[pick];if(!b){ring.hidden=true;return;}const r=$('world').getBoundingClientRect(),v=$('stage').getBoundingClientRect(),x0=Math.max(v.left,r.left+r.width*b[0]/100),y0=Math.max(v.top,r.top+r.height*b[1]/100),x1=Math.min(v.right,r.left+r.width*b[2]/100),y1=Math.min(v.bottom,r.top+r.height*b[3]/100);
  const bada=!!document.fullscreenElement||r.right>innerWidth-60&&innerWidth>innerHeight;box.classList.toggle('tbaayein',bada&&(x0+x1)/2>innerWidth*.56);      // the panel is never on the thing it speaks of
  ring.hidden=x1-x0<8||y1-y0<8;Object.assign(ring.style,{left:x0+'px',top:y0+'px',width:x1-x0+'px',height:y1-y0+'px'});}
function kaunsi(x,y){const r=$('world').getBoundingClientRect(),px=(x-r.left)/r.width*100,py=(y-r.top)/r.height*100,at=spots(here.n);let best='',size=1e9;
  for(const c of cheezein(here.n)){const b=at[c.id];if(!b||px<b[0]-2||px>b[2]+2||py<b[1]-3||py>b[3]+3)continue;const a=(b[2]-b[0])*(b[3]-b[1])*(1+Math.hypot(px-(b[0]+b[2])/2,(py-(b[1]+b[3])/2)*.5625)/20);if(a<size){size=a;best=c.id;}}return best;}
// one line of the film again, by the film's own player; then the panel as it was
function ekLine(n,then){const at=atLine(n);if(!at)return;const keep=F.hissa;khol(false);back=()=>{F.hissa=keep;const h=here;show(h.i,h.k);khol(true);then&&then();gol();};
  F.hissa=[n];BIEVoice.unlock();playing=true;$('play').innerHTML='&#10074;&#10074; Rokiye';show(at[0],at[1]);}
const ruk=stop;stop=function(){ruk();if(back){const b=back;back=null;b();}};
function btn(text,cls,go){const b=el('button',cls,text);b.type='button';b.onclick=go;return b;}
function shuru(){chal.replaceChildren(el('h2','','What do you want to ask?'));const row=el('div'),its=cheezein(here.n);
  its.forEach(c=>{const b=btn(c.naam,'tchip',()=>{pick=pick===c.id?'':c.id;shuru();});b.setAttribute('aria-pressed',String(pick===c.id));row.append(b);});chal.append(row);
  const c=C[pick];
  const qs=sawaal(here.n,pick).slice(0,5);if(qs.length){chal.append(el('h3','',c?c.naam:'About what was just said'));qs.forEach(q=>chal.append(btn(q.kism==='galat'?'Is this true? “'+q.q+'”':q.q,'tq',()=>jawab(q))));}
  else if(c)chal.append(el('p','tchhota','No question about '+c.naam+' is ready up to this line.'));
  chal.append(el('h3','','In the film'),btn('Show this line again','tq',()=>ekLine(here.n,shuru)));
  if(c&&c.lines[0]<here.n)chal.append(btn('Where did we first see this?','tq',()=>ekLine(c.lines[0],shuru)));
  chal.scrollTop=0;gol();}
function jawab(q){chal.replaceChildren(btn('← Back','tchip',shuru),el('h2','',q.kism==='galat'?'Is this true? “'+q.q+'”':q.q));
  if(here&&q.n>here.n)chal.append(el('p','tchhota','The film comes to this in a moment.'));
  if(q.lagta){chal.append(el('h3','','Why it seems so'),el('p','',q.lagta));chal.append(el('h3','','What is so'));}
  const a=el('div','tsach');q.a.forEach(t=>a.append(el('p','',t)));chal.append(a);
  if(q.n)chal.append(btn('See it in the film','tq',()=>ekLine(q.n,()=>jawab(q))));
  if(q.aur)chal.append(btn('One step deeper: '+q.aur.q,'tq',e=>{const d=el('div');d.append(el('h3','',q.aur.q));const p=el('div','tsach');q.aur.a.forEach(t=>p.append(el('p','',t)));d.append(p);e.currentTarget.replaceWith(d);}));chal.scrollTop=0;}
function kholo(x,y){if(playing)stop();here={i:si,k:ki,n:lineOf(si,ki)};pick=x==null?'':kaunsi(x,y);khol(true);shuru();}
function band(go){khol(false);pick='';if(here){const h=here;here=null;show(h.i,h.k);if(go&&!playing)$('play').click();}}
foot.append(btn('Continue the film','',()=>band(true)));
ask.onclick=()=>kholo();
// a touch on the picture; not a drag, not one of the film's own buttons, and not the touch that only wakes the controls
let down=null;$('stage').addEventListener('pointerdown',e=>{down=[e.clientX,e.clientY,film.classList.contains('calm')];},true);
$('stage').addEventListener('click',e=>{if(!down||e.target.closest('button')||Math.hypot(e.clientX-down[0],e.clientY-down[1])>12)return;if(box.hidden){if(!playing&&!here&&$('barfill')&&!BIEFilm.events.length)return;kholo(e.clientX,e.clientY);}else{pick=kaunsi(e.clientX,e.clientY);shuru();}});
addEventListener('resize',gol);addEventListener('keydown',e=>{if(e.key==='Escape'&&!box.hidden)band(false);});
$('play').addEventListener('click',()=>{if(!box.hidden){khol(false);here=null;}});
window.BIETutor={data:D,state:()=>({open:!box.hidden,here,pick,ring:!ring.hidden,buttons:[...box.querySelectorAll('button')].map(b=>b.textContent)}),kholo};
})();
