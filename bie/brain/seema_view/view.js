/* Interaction layer for the studio timeline. All diagrams are painted by its cards. */
(()=>{
'use strict';
const host=document.querySelector('.film'), stage=$('stage'), views=F.explore;
const mint='#58dccc', amber='#ffbd68', rose='#ff98aa', white='#f4fbff', blue='#92b7ff';
function button(v,i){return '<button type="button" data-view="'+i+'"><em>'+String(i+1).padStart(2,'0')+'</em>'+v.title+'</button>';}
host.insertAdjacentHTML('afterbegin',`
<header class="mast"><div class="brand"><svg viewBox="0 0 40 40" aria-hidden="true">
<rect width="40" height="40" rx="11" fill="#006e62"/><path d="M7 31Q25 30 31 7" fill="none" stroke="white" stroke-width="2.8" stroke-linecap="round"/><path d="M7 34L34 12" stroke="#ffc773" stroke-width="2.2" stroke-linecap="round"/><circle cx="23" cy="21" r="3" fill="#ffce80"/></svg>A closer look</div>
<nav class="set" aria-label="Explore">${views.slice(0,5).map(button).join('')}</nav>
<nav class="set" aria-label="Stories">${views.slice(5).map((v,i)=>button(v,i+5)).join('')}</nav></header>
<div class="headrow"><div><div id="which" class="micro"></div><h1 id="topic"></h1></div><label class="mini" id="choose">Function<select id="formula"></select></label><button id="resetlab" hidden>Start over</button></div>
<main class="layout"><section class="chart" aria-label="Interactive diagram"><div class="plotHead"><span id="plotName"></span><span id="plotUnits"></span></div><div id="readouts"></div></section>
<section id="pad" aria-label="Controls and explanation">
<div class="cap"><span id="stepName"></span><span id="counter"></span></div>
<p id="hint"></p><div id="legend"></div>
<div class="sliderbox"><div class="measure"><label for="move" id="moveName"></label><output id="measured"></output></div>
<div class="slide"><input type="range" min="0" max="1000" value="0" step="1" id="move"></div>
<div class="rows"><button id="runlab" class="filled">Play</button><button id="switch" hidden>From left</button><button id="rewind">Reset</button></div></div>
<div id="lesson"></div><details id="examples"><summary>Where is this used?</summary><div id="cases"></div></details><div id="guess" hidden><b id="prompt"></b><div id="choices"></div><div id="reply" role="status"></div></div>
<div class="storyfoot" id="storyfoot" hidden><button id="previous">Back</button><button class="filled" id="advance">Next step</button></div>
</section></main>
<div class="footline"><span id="bottom"></span><span>Drag the slider or press Play.</span></div>`);
$('readouts').before(stage);
const num=(n,p=4)=>n==null?'undefined':String(+Number(n).toFixed(p)).replace('-','−');
const text=(id,s)=>{$(id).textContent=s;};
const row=(id,t)=>{if($(id).innerHTML!==t)$(id).innerHTML=t;};
function tiles(...cols){row('readouts',cols.map(([name,n,color,unit])=>'<div><span>'+name+'</span><b style="color:'+color+'">'+n+(unit?'<small> '+unit+'</small>':'')+'</b></div>').join(''));}
function note(a,b=''){row('lesson',(a?'<strong>'+a+'</strong>':'')+b);}
function key(...pairs){row('legend',pairs.map(([color,label])=>'<span><i style="background:'+color+'"></i>'+label+'</span>').join(''));}
function part(id,obj){let it=TH.items[id];Object.assign(it.now,obj);it.dirty=true;return it;}
function dot(id,x,y,rang,bada=1.03,dikhe=1){part(id,{maan:x,uncha:y,rang,bada,dikhe});}
function board(p1){part('work',{p1,chaudai:97,aks:3.84});}
function measure(label,val){text('moveName',label);text('measured',val);$('move').setAttribute('aria-valuetext',val);}
let i=0,j=0,k=0,v,d,phase,side=1,guess=-1,timer=0,u=0,lo,hi;
const value=x=>x<d.a?lo(x):hi(x);
function plot(r,cy,yr,splitView=false){
  const {a,va,limits,slope}=d,split=v.type==='sides';
  const it=part('grid',{x_se:a-r,x_tak:a+r,x_kadam:r/2,y_se:cy-yr,y_tak:cy+yr,y_kadam:yr/2,chaudai:splitView?55:82,unchai:35,focus:1,at_x:a,jaali:1,ank:0});
  it.x=splitView?65:50;
  part('lo',{se:a-r,tak:a,rang:mint,khula_tak:+(va!==limits[0]),motaai:.67}).fn.ty=lo;
  part('hi',{se:a,tak:a+r,rang:split?amber:mint,khula_se:+(va!==limits[1]),motaai:.67}).fn.ty=hi;
  const showLine=!split&&(!splitView||phase==='check');
  let bounds=[a-r,a+r];
  if(slope){const edges=[a+(cy-yr-va)/slope,a+(cy+yr-va)/slope];bounds=[Math.max(bounds[0],Math.min(...edges)),Math.min(bounds[1],Math.max(...edges))];}
  part('line',{se:bounds[0],tak:bounds[1],motaai:.43,dhaaga:0,a:va-slope*a,b:slope,c:0,d:0,rang:blue,dikhe:+showLine});
  dot('fixed',a,va??0,white,1.04,+(va!=null));
  part('minus',{dikhe:0});part('plus',{dikhe:0});
}
function guide(h){
  const {a,va,r}=d,x=a+h,y=value(x),L=h<0;
  part('secant',{dikhe:1,beech:a+h/2,gap:Math.abs(h),vyp:L?y:va,vyq:L?va:y,lamba:r*2,rang:amber});
  part('rise',{dikhe:1,x1:a,x2:x,y1:va,y2:y,rang:amber});
  dot('plus',x,y,amber);
  return (y-va)/h;
}
function extent(){
  let ys=[...d.left,...d.right].map(p=>p[1]);if(d.va!=null)ys.push(d.va);
  const min=Math.min(...ys),max=Math.max(...ys);
  return [(min+max)/2,Math.max(.01,(max-min)*.565)];
}
function curve(){
  const {a,va,limit,limits:[L,R],slope,r}=d;
  const dist=r*.91*Math.pow(.003,u),h=side*dist;
  text('plotName','f(x) = '+d.label);text('plotUnits','Fixed x = '+num(a));
  if(v.type==='zoom'){
    const scale=64**u,w=r/scale;
    const yr=Math.max(...d.left.concat(d.right).map(p=>Math.abs(p[1]-va)))*1.09/scale;
    plot(w,va,yr);
    const y=value(a+w), line=va+slope*w,err=Math.abs(y-line);
    dot('plus',a+w,y,mint,.87);dot('minus',a+w,line,blue,.73);
    measure('Magnification',num(scale,1)+'×');key([mint,'Curve'],[blue,'Tangent']);
    board('y ≈ '+num(va,3)+' + ('+num(slope,3)+')(x − '+num(a)+')');
    tiles(['Right edge',num(a+w),white],['Curve',num(y),mint],['Line',num(line),blue]);
    note('Gap at the right edge ≈ '+num(err,7),err<1e-12?'Try a different function. This line already fits.':'The gap shrinks even when we magnify both axes together. The tangent gives the local slope.');
    return;
  }
  plot(r,...extent());
  if(v.type==='sides'){
    const x=a-dist,y=a+dist,vl=lo(x),vr=hi(y);
    const rad=Math.min(1.14,.36+dist/r*8),alpha=Math.min(1,dist/r*30);
    dot('minus',x,vl,mint,rad,alpha);dot('plus',y,vr,amber,rad,alpha);
    measure('Distance to x','|h| = '+num(dist));key([mint,'Left height'],[amber,'Right height'],[white,'At x']);
    tiles(['x = '+num(x),num(vl,5),mint],['At '+num(a),num(va),white],['x = '+num(y),num(vr,5),amber]);
    board('x → '+num(a)+'   ·   '+(limit==null?'No common limit':'Limit = '+num(limit)));
    note(limit==null?'The heights stay apart.':va==null?'A hole, but a limit exists.':va!==limit?'The dot is at a different height.':'The two heights meet.',
       'Left → '+num(L)+'. Right → '+num(R)+'. '+(limit==null?'A two-sided limit needs both to agree.':'The limit depends on nearby heights. The value at the point is a separate question.'));
  }else{
    const m=guide(h),rise=value(a+h)-va;
    measure('Move the second dot','h = '+num(h));
    key([mint,'Curve'],[amber,'Chord'],[blue,'Tangent']);
    board('Δy / h ≈ '+num(rise,6)+' / '+num(h,6));
    tiles(['Change in y',num(rise),white],['Chord slope',num(m,5),amber],['Tangent slope',num(slope,5),blue]);
    note('Slope gap ≈ '+num(Math.abs(m-slope),6),'The chord uses two points. Its slope approaches the tangent slope as h approaches zero. Try the other side.');
  }
}
function strips(){
  const {a,u:w,v:z,du,dv,slope,rule}=d;
  const H=.54*Math.min(w/du,z/dv);
  let h=H*Math.pow(.007,u);
  if(phase==='show'||phase==='strips')h=H*(.1+.9*u);
  const dx=du*h,dy=dv*h,A=z*dx,B=w*dy,C=dx*dy,predict=h*slope,actual=(w+dx)*(z+dy)-w*z;
  const W=w+du*H,Z=z+dv*H,S=Math.min(72/W,38/Z);
  part('grid',{dikhe:0,x_se:0,x_tak:W,y_se:0,y_tak:Z,chaudai:W*S,unchai:Z*S});
  part('bands',{u:w,v:z,du:dx,dv:dy});
  key([mint,'Right strip'],[amber,'Top strip'],[rose,'Corner']);
  text('plotName','A = '+d.label);text('plotUnits','x = '+num(a)+'   ·   '+num(w)+' × '+num(z));
  measure('Change in x','h = '+num(h)+(phase?' cm':''));
  board(phase?v.steps[k][2]:'ΔA / h = '+num(slope)+' + '+(du*dv===1?'':num(du*dv))+'h');
  if(phase==='check'){
    compare(predict,actual);
  }else if(phase==='show'){
    tiles(['New width',num(w+dx,3),mint,'cm'],['New height',num(z+dy,3),amber,'cm'],['New area',num(w*z+actual,3),white,'cm²']);
    note('');
  }else{
    tiles(['Right strip',num(A,4),mint],['Top strip',num(B,4),amber],['Corner',num(C,6),rose]);
    if(!phase)note('ΔA / h ≈ '+num(actual/h,5)+'   →   '+num(slope),
      (w===z&&du===1&&dv===1?'Two strips of area xh and one corner h² give 2x + h after division by h.':'The strips give v·Δu and u·Δv. The corner adds Δu·Δv. After division by h only the strips survive in the limit.')+' Here A′(x) = '+rule+'.');
    else note('Added area ≈ '+num(actual,5)+' cm²',phase==='strips'?'The two strips cover '+num(A+B,4)+' cm². Look at what is left.':phase==='close'?'A′(x) = '+rule+'. At x = '+num(a)+', the two side lengths add to '+num(slope)+'.':'Area gained per cm ≈ '+num(actual/h,5)+'. The corner contributes '+num(C/h,5)+' per cm.');
  }
}
function angle(){
  const x=.915*Math.pow(.025,u)/(d.k*(1+.045*(d.k-1))),theta=d.k*x;
  const s=Math.sin(theta),c=Math.cos(theta),t=Math.tan(theta);
  part('grid',{dikhe:0,x_se:-1.25,x_tak:1.25,y_se:-1.1,y_tak:1.4,chaudai:45,unchai:45});
  part('angles',{angle:theta});
  text('plotName',d.label);text('plotUnits','x = '+num(x,5)+' rad');
  measure('Angle θ = '+(d.k===1?'x':d.k+'x'),'θ = '+num(theta,5));
  key([mint,'Inner triangle'],[amber,'Sector'],[rose,'Outer triangle']);
  board('sin θ / 2  <  θ / 2  <  tan θ / 2');
  tiles(['Inner area',num(s/2,7),mint],['Sector area',num(theta/2,7),amber],['Outer area',num(t/2,7),rose]);
  note('cos θ < sin θ / θ < 1',num(c,6)+' < '+num(s/theta,6)+' < 1. As x = '+num(x,6)+' approaches zero, the bounds meet at 1. The ratio is unchanged for −θ.');
}
function compare(pred,actual){
  tiles(['Predicted',num(pred,5),mint],['From model',num(actual,5),amber],['Gap',num(Math.abs(pred-actual),6),rose]);
  const match=guess===v.index;
  note(match?'Your prediction fits.':'Compare with your first guess.', 'You chose “'+v.choices[guess]+'”. '+v.check+' '+v.test);
}
function trace(){
  const {a,r,va,heights,window:[start],step,slope}=d;
  const last=heights[heights.length-1][1];
  plot(r,...extent(),true);
  const drop=phase==='drop',whole=phase==='average',near=phase==='near';
  const h=(whole?start-a:near?-step:step*(phase==='check'?1:side)*.84*Math.pow(.008,u));
  const t=drop?start+(a-start)*u:whole||near?a+h*(1-u):a+h;
  const y=thTaar(heights)(t);
  const scale=part('worldScale',{x_se:-1,x_tak:1,y_se:-last,y_tak:0,chaudai:18,unchai:38,dikhe:0});
  scale.x=20.5;scale.y=23;
  part('object',{x:0,y:-y,rang:amber,r:0});
  text('plotName','s(t) = '+d.label);text('plotUnits','Fall (m) ↑   Time (s) →');
  board(v.steps[k][2]);
  if(drop){
    part('fixed',{dikhe:0});part('secant',{dikhe:0});part('rise',{dikhe:0});
    dot('minus',t,y,amber);
    tiles(['Time',num(t,3),amber,'s'],['Distance',num(y,3),mint,'m'],['Target',num(a),white,'s']);
    measure('Camera frame','t = '+num(t,3)+' s');note('');key([mint,'Distance curve'],[amber,'Current frame']);
  }else{
    guide(h);
    key([mint,'Distance curve'],[amber,'Interval'],[white,'Target']);
    if(whole||near){
      dot('minus',t,y,white,.88);
      measure('Replay interval','t = '+num(t,3)+' s');
      tiles(['Start',num(a+h,3),amber,'s'],['End',num(a),white,'s'],['Average',num((va-value(a+h))/(-h),4),mint,'m/s']);
      note('Over '+num(-h)+' s, it falls '+num(va-value(a+h))+' m.',whole?'Does that tell us how fast it is moving at the end?':'The average changes when we shorten the interval.');
    }else{
      measure('Time difference','h = '+num(h,5)+' s');
      if(phase==='check')compare(slope*h,y-va);
      else{
        const before=(va-lo(a-Math.abs(h)))/Math.abs(h),after=(hi(a+Math.abs(h))-va)/Math.abs(h);
        tiles(['Earlier',num(before,4),side<0?amber:mint],['Later',num(after,4),side>0?amber:mint],['Gap',num(after-before,5),white]);
        note('Average speeds in m/s',phase==='expand'?'The unchanged distance cancels. The shorter the interval, the smaller the square term.':phase==='divide'?'The difference quotient is defined for h ≠ 0. Watch the term containing h shrink.':'Choose a side. Both intervals touch the same instant. Their speeds are getting closer.');
      }
    }
  }
}
function render(){
  $('move').value=Math.round(1000*u);
  if(v.type==='sector')angle();
  else if(v.type==='area'||v.sides)strips();
  else if(phase)trace();
  else curve();
  thingsStep(performance.now());
}
function pauseLab(){cancelAnimationFrame(timer);timer=0;text('runlab',u>=.999?'Replay':'Play');}
function playLab(){
  if(timer){pauseLab();return;}
  if(u>=.999)u=0;
  const duration=phase?3200:6200;
  const origin=performance.now()-duration*u;
  text('runlab','Pause');
  function tick(t){u=Math.min(1,Math.max(0,(t-origin)/duration));render();if(u<1)timer=requestAnimationFrame(tick);else pauseLab();}
  timer=requestAnimationFrame(tick);
}
function openView(n=0,f=0,s=0){
  pauseLab();
  if(i!==n||s===0)guess=-1;
  i=n;j=f;k=s;v=views[i];d=v.data[j];phase=v.steps?v.steps[k][3]:'';
  window.BIEFilm.state().go(i,k);
  if(d.left){lo=thTaar(d.left);hi=thTaar(d.right);}
  side=phase?-1:1;u=0;
  for(const b of document.querySelectorAll('[data-view]'))b.setAttribute('aria-pressed',+b.dataset.view===i);
  text('which',phase?'Guided story':'Explore  /  '+String(i+1).padStart(2,'0'));
  text('topic',v.heading);
  $('examples').hidden=!v.uses.length;$('examples').open=false;
  $('cases').replaceChildren(...v.uses.map(([title,body])=>{
    const p=document.createElement('p'),s=document.createElement('strong');
    s.textContent=title;p.append(s,document.createTextNode(body));return p;
  }));
  $('choose').hidden=!!phase;$('resetlab').hidden=!phase;
  const both=v.type==='chord'||(!v.sides&&['close','expand','divide'].includes(phase));
  $('switch').hidden=!both;text('switch',side>0?'From left':'From right');
  $('storyfoot').hidden=!phase;$('guess').hidden=!phase||k>0;
  text('stepName',phase?'Step '+(k+1)+' of '+v.steps.length:'Try it');
  text('hint',phase?v.steps[k][0]:v.why);
  text('bottom',phase?v.bottom:(v.type==='sector'?'Only acute positive angles are drawn.':v.type==='area'?'Lengths are positive. The strips show an increase.':'The dashed vertical marks the fixed input.'));
  if(phase){
    text('counter','');text('prompt',v.guess);text('reply','');
    $('choices').replaceChildren(...v.choices.map((s,idx)=>{
      const b=document.createElement('button');b.textContent=s;
      b.onclick=()=>{guess=idx;Array.from($('choices').children).forEach(c=>c.setAttribute('aria-pressed',c===b));text('reply','Keep that guess. Test it in the next steps.');$('advance').disabled=false;};
      return b;
    }));
    $('previous').disabled=k===0;$('advance').disabled=k===0&&guess<0;
    text('advance',k===v.steps.length-1?'Start over':'Next step');
  }else{
    $('formula').replaceChildren(...v.data.map((x,z)=>new Option(x.label,z)));
    $('formula').value=j;text('counter',(j+1)+' / '+v.data.length);
  }
  render();pauseLab();
}
function begin(idx,step=0){
  openView(idx,0,step);
  if(innerWidth<=850&&document.querySelector('.chart').getBoundingClientRect().top<0)document.querySelector('.chart').scrollIntoView({block:'start'});
  if(phase&&!matchMedia('(prefers-reduced-motion: reduce)').matches)playLab();}
document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>begin(+b.dataset.view));
$('formula').onchange=()=>openView(i,+$('formula').value);
$('move').oninput=()=>{u=+$('move').value/1000;pauseLab();render();};
$('runlab').onclick=playLab;
$('rewind').onclick=()=>{u=0;pauseLab();render();};
$('switch').onclick=()=>{side*=-1;text('switch',side>0?'From left':'From right');u=0;pauseLab();render();playLab();};
$('resetlab').onclick=()=>begin(i);
$('previous').onclick=()=>begin(i,k-1);
$('advance').onclick=()=>begin(i,(k+1)%v.steps.length);
document.addEventListener('visibilitychange',()=>{if(document.hidden)pauseLab();});
window.seemaLab={open:openView,set:p=>{u=Math.max(0,Math.min(1,p));pauseLab();render();},state:()=>({i,j,k,u,side,guess,phase})};
openView();
})();
