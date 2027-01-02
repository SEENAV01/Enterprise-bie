/* Run in the console of the local demo with await screenTest().
   No network, all positions are CSS pixels. A learner verdict is a separate test. */
async function screenTest(){
  const el=id=>document.getElementById(id);
  const issues=[],seen=[],frames=[],lab=window.seemaLab;
  const q=(s)=>Array.from(document.querySelectorAll(s));
  const wait=()=>new Promise(ok=>setTimeout(ok,10));
  let context;
  const error=s=>{if(issues.length<35)issues.push([context,s]);};
  function inspect(){
    if(document.documentElement.scrollWidth>innerWidth+1)error('page overflow');
    const gl=window.BIEFilm.audit();
    if(gl.outside.length||gl.ghost.length)error(gl);
    const texts=[],stage=el('stage').getBoundingClientRect();
    const overlap=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>1.2&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>1.2;
    const add=(rect,label,owner)=>{
      if(!(rect.width&&rect.height))return;
      if(rect.left< -1||rect.right>innerWidth+1)error('viewport '+label);
      for(const [r,name,p] of texts)if(p!==owner&&overlap(rect,r))error('overlap '+name+' / '+label);
      texts.push([rect,label,owner]);
    };
    for(const e of q('.mast *, .headrow *, .plotHead *, #pad *, #readouts *, .footline *, #stage .things text')){
      if(!e.getClientRects().length||e.closest('details:not([open]) #cases, [hidden],option')||getComputedStyle(e).visibility==='hidden')continue;
      const r=e.getBoundingClientRect();
      if(e.clientWidth&&e.scrollWidth>e.clientWidth+2&&e.tagName!=='SELECT')error('box '+e.id);
      if(e.closest('svg')){
        if(e.tagName!=='text'||!e.textContent)continue;
        if(r.x<stage.x-1||r.right>stage.right+1||r.y<stage.y-1||r.bottom>stage.bottom+1)error('stage cut '+e.textContent);
        add(r,e.textContent,e);
      }else if(e.tagName==='SELECT'){
        const c=document.createElement('canvas').getContext('2d'),s=getComputedStyle(e);
        c.font=[s.fontWeight,s.fontSize,s.fontFamily].join(' ');
        const label=e.selectedOptions[0].text;
        if(c.measureText(label).width+34>r.width)error('select cut '+label);
        add(r,label,e);
      }else for(const child of e.childNodes)if(child.nodeType===3&&child.nodeValue.trim()){
        const ran=document.createRange();ran.selectNodeContents(child);
        for(const b of ran.getClientRects())add(b,child.nodeValue,e);
      }
    }
    if(!el('stage').querySelector('[data-naam="work"] text')||!el('stage').querySelector('.things :is(path,circle,polygon,polyline,line)'))error('no drawing');
    if(/NaN|Infinity/.test(el('stage').innerHTML+el('readouts').innerText))error('numeric');
    if(/BIE|NCERT|undefined m/.test(document.body.innerText))error('internal label');
    frames.push(context);
  }
  for(let a=0;a<5;a++)for(let b=0;b<10;b++){
    lab.open(a,b);await wait();const before=el('readouts').innerText;
    for(const p of [0,.42,1]){lab.set(p);context=[a,b,p];inspect();}
    if(before===el('readouts').innerText)error('values did not move');
    if(a===0){el('switch').click();lab.set(.28);context=[a,b,'left'];inspect();}
    if(!b){el('examples').open=true;context=[a,b,'examples'];inspect();el('examples').open=false;}
    seen.push([a,b]);await wait();
  }
  for(let a of [5,6]){
    document.querySelector('[data-view="'+a+'"]').click();lab.set(0);
    if(!el('advance').disabled)error('guess not required');
    el('choices').querySelector('button').click();
    if(el('advance').disabled||el('reply').innerText.includes('correct'))error('guess feedback');
    for(let b=0;b<F.explore[a].steps.length;b++){
      if(b)el('advance').click();
      for(const p of [0,.5,1]){
        lab.set(p);context=[a,'story',b,p];
        if(lab.state().k!==b||window.BIEFilm.state().shot!==a)error('step out of sync');
        const equation=el('stage').querySelector('[data-naam="work"] text').textContent;
        if(equation.replace(/\s/g,'')!==F.explore[a].steps[b][2].replace(/\s/g,''))error('board out of sync '+equation);
        if(el('hint').innerText!==F.explore[a].steps[b][0])error('story text out of sync');
        inspect();
      }
      await wait();
    }
    el('previous').click();lab.set(.3);
    if(lab.state().k!==F.explore[a].steps.length-2)error('back');
    el('resetlab').click();lab.set(0);
    if(!el('advance').disabled)error('reset');
  }
  lab.open();const urls=performance.getEntriesByType('resource').filter(e=>!e.name.startsWith('data:')).map(e=>e.name);
  return {width:innerWidth,height:innerHeight,combinations:seen.length,frames:frames.length,issues,urls};
}
