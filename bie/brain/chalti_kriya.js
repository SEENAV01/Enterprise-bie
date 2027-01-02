/* BIE 45b. Original BIE 45 drawing path retained. Canvas 2D. The caller draws the original image once per frame.
   Source polygons use percent coordinates. A local frame uses actual pixels.
   A clean background plate (p.saaf) is optional. No mutable playback state. */
;(function(root){
'use strict'
const KRIYA = root.KRIYA || (root.KRIYA = {})
const PI=Math.PI, TAU=2*PI, {cos,sin,sqrt,abs,min,max,hypot}=Math
const sat=x=>max(0,min(1,x)), mix=(a,b,u)=>a+(b-a)*u, step=(x,a,b)=>sat((x-a)/(b-a))
const ease=u=>u*u*(3-2*u), sm=(x,a=0,b=1)=>ease(step(x,a,b)), fract=x=>x-Math.floor(x)
const beej=(i,j=0,s=0)=>fract(sin(i*127.1+j*311.7+s*74.7)*43758.5453)
const kitna=(p,t)=>p.kitne===0?sat(p.pehle||0):mix(sat(p.pehle||0),sat(p.kitne??1),step(t,p.at||0,(p.at||0)+max(.0001,p.samay||4)))
const V=(x,y)=>[x,y], dot=(a,b)=>a[0]*b[0]+a[1]*b[1], sub=(a,b)=>V(a[0]-b[0],a[1]-b[1])
const add=(a,b,k=1)=>V(a[0]+b[0]*k,a[1]+b[1]*k), norm=v=>hypot(...v)||1
const unit=v=>{const n=norm(v);return V(v[0]/n,v[1]/n)}
const mid=(a,b,f=.5)=>add(a,sub(b,a),f)
function box(P){
 let l=Infinity,r=-l,t=l,b=-l
 for(const [x,y] of P){l=min(l,x);r=max(r,x);t=min(t,y);b=max(b,y)}
 return {l,r,t,b,w:max(.01,r-l),h:max(.01,b-t),x:(l+r)/2,y:(t+b)/2}
}
function path(c,P,closed=true){
 c.beginPath();c.moveTo(...P[0]); for(let i=1;i<P.length;i++)c.lineTo(...P[i]);if(closed)c.closePath()
}
function style(c,f,s,w=1){if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.stroke()}}
function poly(c,P,f,s,w){path(c,P);style(c,f,s,w)}
function line(c,P,s,w=1){path(c,P,false);style(c,null,s,w)}
function oval(c,x,y,a,b,f,s,w=1,ang=0){
 if(a<=0||b<=0)return
 c.beginPath();c.ellipse(x,y,a,b,ang,0,TAU);style(c,f,s,w)
}
function disk(c,x,y,r,f,s,w){oval(c,x,y,r,r,f,s,w)}
function rect(c,x,y,w,h,r,f,s,d=1){
 if(w<=0||h<=0)return
 c.beginPath();c.roundRect(x,y,w,h,min(r,w/2,h/2));style(c,f,s,d)
}
function stops(g,colors){colors.forEach((a,i)=>g.addColorStop(i/(colors.length-1),a));return g}
function grad(c,x,y,X,Y,...a){return stops(c.createLinearGradient(x,y,X,Y),a)}
function halo(c,x,y,r,color,edge='#ffffff00'){
 if(r<=0)return
 const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,color);g.addColorStop(1,edge)
 c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)
}
function alpha(c,v,f){c.save();c.globalAlpha=(typeof c.globalAlpha==='number'?c.globalAlpha:1)*sat(v);f();c.restore()}
function inside(c,P,f){
 c.save()
 if(P.length===4&&P[0][1]===P[1][1]&&P[1][0]===P[2][0]&&P[2][1]===P[3][1]&&P[3][0]===P[0][0]){
  c.beginPath();c.rect(P[0][0],P[0][1],P[1][0]-P[0][0],P[2][1]-P[0][1])
 }else path(c,P)
 c.clip();f();c.restore()
}
function local(c,x,y,a,f){c.save();c.translate(x,y);if(a)c.rotate(a);f();c.restore()}
function atY(P,y){
 let xs=[]
 for(let i=0,j=P.length-1;i<P.length;j=i++){
  const a=P[j],b=P[i];if((a[1]>y)!=(b[1]>y))xs.push(mix(a[0],b[0],(y-a[1])/(b[1]-a[1])))
 }
 xs.sort((a,b)=>a-b);return xs
}
function span(P,y){
 const xs=atY(P,y);let l=0,r=0
 for(let i=0;i+1<xs.length;i+=2)if(xs[i+1]-xs[i]>r-l){l=xs[i];r=xs[i+1]}
 return [l,r]
}
function within(P,y,u){const [l,r]=span(P,y);return mix(l,r,u)}
function contains(P,x,y){return atY(P,y).filter(t=>t>x).length%2===1}
function basis(P,a){
 const ex=V(cos(a),sin(a)),ey=V(-sin(a),cos(a)),xy=p=>V(dot(p,ex),dot(p,ey))
 const B=box(P.map(xy)),o=add(add([0,0],ex,B.x),ey,B.y)
 const map=p=>xy(sub(p,o))
 return {a,ex,ey,o,w:B.w,h:B.h,poly:P.map(map),map,world:(x,y)=>add(add(o,ex,x),ey,y)}
}
function axis(P){
 let best=basis(P,0)
 for(let i=0;i<P.length;i++){
  const v=sub(P[(i+1)%P.length],P[i])
  let z=basis(P,Math.atan2(v[1],v[0]));if(z.w*z.h<best.w*best.h*.975)best=z
 }
 let a=best.a+(best.w<best.h?PI/2:0)
 if(max(best.w,best.h)<1.32*min(best.w,best.h))a=0
 while(a>PI/2)a-=PI
 while(a<=-PI/2)a+=PI
 return basis(P,a)
}
function prepare(p){
 const P=(p.jagah||[]).filter(v=>Array.isArray(v)&&Number.isFinite(v[0]+v[1])).map(v=>[...v])
 const jagah=P.length>=3?P:[[30,30],[70,30],[70,70],[30,70]]
 return {jagah,seed:Number(p.beej)||0}
}
function scene(h,p,W,H){
 const pt=q=>V(q[0]*W*.01,q[1]*H*.01),P=h.jagah.map(pt),b=box(P),A=axis(P),scale=min(W/1280,H/720)
 const S=p.srot?pt(p.srot):V(b.x+b.w*.6,max(30*scale,b.t-100*scale))
 const T=p.tak?pt(p.tak):V(b.x,min(H*.94,b.b+H*.19))
 let m=p.beech?pt(p.beech):V(b.x,b.y)
 if(!contains(P,...m))m=V(within(P,b.y,.5),b.y)
 const iw=p.imgW||p.img?.naturalWidth||p.img?.width||W,ih=p.imgH||p.img?.naturalHeight||p.img?.height||H
 const r=(i,j)=>beej(i,j,h.seed),C={main:'#208db7',gehra:'#124b72',halka:'#c6f6ff',...p.rang}
 return {W,H,P,b,m,A,S,T,p,pt,iw,ih,C,r,z:scale,D:max(5*scale,min(A.w,A.h)),a:p.disha||[1,0]}
}
function register(name,inputs,render){
 KRIYA[name]={chahiye:['jagah',...inputs],shuru:prepare,bana(c,W,H,t,p,h){
  const u=kitna(p,t);if(u<=0||W<=0||H<=0)return
  if(!h?.jagah)h=prepare(p)
  const g=scene(h,p,W,H)
  // Useful defaults for a caller with just a photograph and an outline.
  if(!p.srot){
   const {b,z}=g
   if(name==='ubalna')g.S=V(b.x,min(H-24*z,b.b+64*z))
   if(name==='dabna'||name==='tootna')g.S=V(b.x,max(8*z,b.t-80*z))
   if(name==='jamna'||name==='boond_banna')g.S=V(max(30*z,b.l-83*z),b.y)
   if(name==='chumbak_kheenchna')g.S=V(b.l>W-b.r?b.l*.39:b.r+.61*(W-b.r),b.y)
   if(name==='lehar')g.S=g.A.world(-g.A.w*.55,0)
   if(name==='roshni_ka_mudna'||name==='roshni_sokhna')g.S=V(W*.09,H*.12)
  }
  c.save()
  try{
   c.lineCap='round';c.lineJoin='round'
   if(p.tez)c.imageSmoothingEnabled=false
   if(p.look==='photo'||(name==='lehar'&&p.nazar==='satah'))photo(c,g,u,name,render,h)
   else render(c,g,u)
  }finally{c.restore()}
 }}
}
// 45b. A still and a set of masks are the only scene inputs. Caches hold
// background estimates, never a previous animation frame or a playhead.
const plates45=new WeakMap()
function canvas45(c,w,h){
 let v
 if(typeof OffscreenCanvas!=='undefined')v=new OffscreenCanvas(w,h)
 else if(typeof c.canvas?.cloneNode==='function'){v=c.canvas.cloneNode(false);v.width=w;v.height=h}
 else if(c.canvas?.constructor&&c.canvas.constructor!==Object){
  try{v=new c.canvas.constructor(w,h)}catch(e){return null}
 }
 return v?.getContext?v:null
}
function outline45(g,points){return Array.isArray(points)&&points.length>=3&&Array.isArray(points[0])?points.map(g.pt):null}
function asPart(g,P){return {...g,b:box(P),P}}
// One binary clip for the entire operation, including lighting, ripples,
// displaced subject, infill and shadow. Intersect the row spans with the
// analytic polygon. The pixel centre rule is independent of edge AA.
const masks45=new WeakMap()
function seal45(c,g,P,draw){
 const {W,H,cacheKey}=g,key=JSON.stringify([P,W,H])
 let record=masks45.get(cacheKey)
 if(record?.key!==key){
  const mask=canvas45(c,W,H),layer=canvas45(c,W,H)
  if(!layer||!mask)return inside(c,P,()=>draw(c))
  const b=box(P),a=mask.getContext('2d')
  for(let y=max(0,Math.floor(b.t));y<min(H,Math.ceil(b.b));y++){
   const xs=atY(P,y+.5)
   for(let i=1;i<xs.length;i+=2){
    const l=Math.ceil(xs[i-1]),r=Math.floor(xs[i])
    if(r>l)a.fillRect(l,y,r-l,1)
   }
  }
  record={key,mask,layer};masks45.set(cacheKey,record)
 }
 const {layer,mask}=record,q=layer.getContext('2d')
 q.clearRect(0,0,W,H);q.save()
 try{
  q.lineJoin=q.lineCap='round';draw(q)
  q.globalCompositeOperation='destination-in';q.drawImage(mask,0,0)
 }finally{q.restore()}
 c.drawImage(layer,0,0)
}
// Normalised pull-push. Remove every moving silhouette from a copy, then
// pool the visible surroundings at successively coarser scales. Fill back
// from coarse to fine. This samples all sides and never repeats a single tile.
function clean45(c,g,sets,pad){
 const {W,H,p}=g,base=canvas45(c,W,H)
 if(!base||!p.img)return null
 const a=base.getContext('2d');a.drawImage(p.img,0,0,W,H)
 a.globalCompositeOperation='destination-out';a.lineJoin='round'
 for(const P of sets)poly(a,P,'#000','#000',2*pad)
 a.globalCompositeOperation='source-over'
 const tower=[base]
 while(tower.length<13){
  const prev=tower[tower.length-1],w=Math.ceil(prev.width/2),h=Math.ceil(prev.height/2)
  if(w<1||h<1)break
  const thin=canvas45(c,w,h),q=thin.getContext('2d')
  q.drawImage(prev,0,0,w,h)
  // Raise confidence in cells with only a sliver of valid background.
  q.drawImage(thin,0,0);q.drawImage(thin,0,0)
  tower.push(thin)
  if(w===1&&h===1)break
 }
 for(let i=tower.length-2;i>=0;i--){
  const old=tower[i],q=old.getContext('2d')
  q.globalCompositeOperation='destination-over';q.drawImage(tower[i+1],0,0,old.width,old.height);q.globalCompositeOperation='source-over'
 }
 return base
}
function remove45(c,g,sets=[g.P],slot='base',amount=3.1){
 const {p,W,H,z,cacheKey}=g,pad=max(1.25,z*amount)
 sets=sets.filter(P=>P?.length>=3)
 if(!sets.length)return null
 let plate=p.saaf
 if(!plate&&p.img){
  let cache=plates45.get(cacheKey)
  if(!cache||cache.img!==p.img||cache.W!==W||cache.H!==H){cache={img:p.img,W,H,parts:{}};plates45.set(cacheKey,cache)}
  const key=JSON.stringify([sets,pad]),prev=cache.parts[slot]
  if(!prev||prev.key!==key)cache.parts[slot]={key,plate:clean45(c,g,sets,pad*1.9)}
  plate=cache.parts[slot].plate
 }
 for(const P of sets){
  if(!plate){clearOld(c,asPart(g,P));continue}
  const b=box(P),w=b.w+2*pad,h=b.h+2*pad
  const Q=P.map(([x,y])=>[b.x+(x-b.x)*w/b.w,b.y+(y-b.y)*h/b.h])
  c.save()
  path(c,Q);c.clip()
  c.drawImage(plate,0,0,W,H);c.restore()
 }
 return plate
}
function photo(c,g,u,name,draw,h){
 g.cacheKey=h
 const {p}=g
 const go=c=>{
  const f=photoPaths[name]
  if(f){f(c,g,u);return}
  if(name==='lehar'&&p.nazar==='satah'){water45(c,g,u);return}
  draw(c,g,u)
  if(p.wajah)light45(c,g,u)
 }
 const vessel=name==='pighalna'&&outline45(g,p.bartan)
 // In a side view a solid may project above a shallow dish. Only
 // the pool is confined to the dish. When the entire subject is
 // inside, use the stronger guarantee on the complete operation.
 if(vessel&&g.P.some(q=>!contains(vessel,...q))){
  g.poolMask=vessel
  go(c);return
 }
 if(vessel||name==='nadi_ka_kataav'||(name==='lehar'&&p.nazar==='satah'))seal45(c,g,vessel||g.P,go)
 else go(c)
}
// 1. No drawn lamp, hand, sun or burner. An existing source only lights
// the facing surface. An absent one casts a wider soft pool on the scene.
function light45(c,g,u,fall='dhoop',strength=1){
 const {p,S,b,m,P,z}=g,{kya=fall,hai=true}=p.wajah||{}
 const tint={aag:'#ff9732',dhoop:'#ffebac',thand:'#b2ebff',haath:'#36210f',zor:'#211b17'}[kya]
 if(!tint)return
 const d=unit(sub(m,S)),q=contains(P,...S)?S:hit(P,S,d)?.point||S
 const R=max(38*z,min(max(b.w,b.h)*.78,340*z)),hard=kya==='haath'||kya==='zor'
 alpha(c,strength*sm(u,0,.19)*(.96+.04*sin(u*39)),()=>{
  if(!hai)halo(c,...mid(S,q,.48),R*1.34,tint+(hard?'59':'68'),tint+'00')
  inside(c,P,()=>halo(c,...q,R,tint+(hard?'47':'66'),tint+'00'))
 })
}
function simmer45(c,g,u){
 const {P,b,z,r,S}=g
 light45(c,g,u,'aag')
 const heat=sm(u,0,.28)
 inside(c,P,()=>{
  for(let i=0;i<93;i++){
   const tick=(u-.035-r(i,5)*.48)*(1.69+1.53*r(i,7))
   if(tick<=0)continue
   const f=fract(tick),v=rise(f),y=b.b-b.h*(.017+.976*v.y)
   const [l,h]=span(P,y),R=min(21*z,b.h*.085)*( .20+.89*r(i,11)**2)*v.r
   const x=mix(mix(l,h,.055+.89*r(i,4)),max(l,min(h,S[0])),.54*(1-f)**3)+sin(16*f+i)*min((h-l)*.03,7*z)
   const e=c.createRadialGradient(x-R*.26,y-R*.29,R*.03,x,y,R)
   stops(e,['#f5ffff24','#ffffff05','#02070d66','#fcffffb8'])
   oval(c,x,y,R,R*(.94+.08*sin(i+f*19)),e)
   c.beginPath();c.arc(x,y,R*.74,3.78,5.25);style(c,null,'#fffef4df',min(.19*R,1.8*z))
   if(f>.92)oval(c,x,b.t+4*z,R*2.1,R*.29,null,'#ffffff63',z)
  }
  for(let i=0;i<25;i++){
   let x=within(P,b.t+.05*b.h,r(i,35)),y=b.t+b.h*.027+sin(45*u+i)*heat*4*z
   oval(c,x,y,z*(5+25*r(i,36)),1.8*z,'#ffffff42')
  }
 })
}
// 2. The liquid is a resampling of the subject, including its own colour.
// Its gloss is neutral. A supplied vessel clips the full operation above.
function melt45(c,g,u){
 const {p,b,P,r,z,W,H,iw,ih,S}=g
 const f=sm(u,.055,1),k=Math.cbrt(1-f),x=b.x,y=b.b-b.h*.125
 if(f<.0001){light45(c,g,u);return}
 const side=unit(sub([x,y],S)),dx=side[0]*f*b.w*.132
 const q=.11+.89*sqrt(f),R=q*b.w*1.14,B=q*min(b.h*.34,b.w*.41)
 const rim=[]
 for(let i=0;i<100;i++){
  const a=i*TAU/100,d=1+.054*sin(4*a+.3)+.039*sin(7*a-2*f)+.022*cos(11*a+1.2)
  rim.push([x+R*cos(a)*d-dx*.54,y+B*sin(a)*d-f*b.h*.073])
 }
 const shadow=outline45(g,p.chhaya)
 remove45(c,g,[P,shadow])
 if(shadow&&k>0){
  const J=asPart(g,shadow)
  pose(c,J,[x,y],dx,0,0,k,k)
 }
 const puddle=c=>alpha(c,sm(f,0,.14),()=>{
  poly(c,rim,'#1d120f35','#14070042',3.6*z)
  inside(c,rim,()=>{
   const cy=b.y
   if(p.img){
    const [l,h]=span(P,cy),a=(h-l)*.41
    const w=max(1,a*1.7),hh=max(1,min(b.h*.27,w*.5))
    alpha(c,p.paradarshi ? .37 : .91,()=>c.drawImage(p.img,(mix(l,h,.5)-w/2)*iw/W,(cy-hh*.5)*ih/H,w*iw/W,hh*ih/H,x-R*1.5,y-B*1.7,R*3,B*3))
   }else poly(c,rim,p.rang?.main||'#eee9de')
   poly(c,rim,grad(c,x,y-B,x,y+B,'#fffefa43','#ffffff04','#24180020','#ffffff56'))
   for(let i=0;i<22;i++){
    const a=TAU*r(i,6),s=.46+.48*r(i,7)
    oval(c,x+cos(a)*R*s,y+sin(a)*B*s-B*.21,(1+r(i,4)*10)*z,.95*z,'#ffffff71',null,0,.08*sin(i))
   }
  })
  for(const n of [4,29,54,75,89])line(c,rim.slice(n,n+7),'#ffffffac',1.9*z)
 })
 if(g.poolMask)seal45(c,g,g.poolMask,puddle)
 else puddle(c)
 if(k>.001){
  const sy=k**1.5,sx=k**.75,yy=y+(b.b-y)*k
  const pivot=[b.x,b.b]
  local(c,x+dx,yy-b.h*.07*sy,0,()=>{
   c.scale(1,.32)
   halo(c,0,0,b.w*.61*sx,'#26140069','#35190000')
  })
  local(c,x+dx,yy,0,()=>{
   c.scale(sx,sy);c.translate(-pivot[0],-pivot[1])
   // Progressive rounding softens exposed corners before the last bit melts.
   if(P.length<=18){
    rounded(c,P,min(b.w,b.h)*f*.15)
    c.clip()
   }
   cut(c,g)
   light45(c,g,u,'dhoop',.76)
  })
 }
}
// 3. Surface wave. Approximate projected circular wavefronts. Refraction
// displaces a narrow strip of the actual reflection beside each crest.
function water45(c,g,u){
 const {p,b,m,z,W,H,P}=g
 const floater=outline45(g,p.tairta||p.tairti),bead=outline45(g,p.boond)
 const parts=[floater,bead].filter(Boolean)
 const origin=p.beech?m:p.srot&&contains(P,...g.S)?g.S:m
 const [x,y]=origin,aspect=max(.13,min(1,p.anupat??min(.72,b.h/b.w*.98)))
 const reach=max(...P.map(a=>hypot(a[0]-x,(a[1]-y)/aspect)))
 const start=bead?.length ? .118 : .014
 const t=step(u,start,1)
 if(p.wajah&&!p.wajah.hai)light45(c,g,u,'zor',.58)
 const clean=parts.length?remove45(c,g,parts,'surface',2.3):null
 if(bead&&u<start){
  const d=box(bead),j=asPart(g,bead)
  pose(c,j,[d.x,d.y],(x-d.x)*(u/start)**2,(y-d.y)*(u/start)**2,0,1,1)
 }
 if(t>0){
  const dist=reach*.94*t,lambda=min(b.w*.088,reach*.145)
  for(let i=0;i<7;i++){
   const R=dist-i*lambda*.75
   if(R<.01)continue
   const life=sm(R,0,lambda*.53)*(1-.60*sat(R/reach))*(1-.11*i)*.86
   const B=aspect*R,band=max(.6*z,min(R*.27,lambda*.14))
   const cy=y+R*R/max(1,reach)*aspect*(1-aspect)*.36
   // thinner, more closely spaced crests on the far side
   alpha(c,life,()=>{
    for(const side of [-1,1]){
     const a=side<0?PI:0,k=side<0 ? .69 : 1
     c.save();c.beginPath()
     c.ellipse(x,cy,R+band*k,B+band*k*aspect,0,a,a+PI)
     c.ellipse(x,cy,max(.01,R-band*k),max(.01,B-band*k*aspect),0,a+PI,a,true);c.closePath();c.clip()
     if(p.img){
      const top=max(0,cy-B-band),left=max(0,x-R-band),w=min(W-left,2*(R+band)),h=min(H-top,2*(B+band))
      if(w>0&&h>0&&clean)c.drawImage(clean,left,top,w,h,left,top+side*min(band*.6,5*z),w,h)
      else if(w>0&&h>0)c.drawImage(p.img,left*g.iw/W,top*g.ih/H,w*g.iw/W,h*g.ih/H,left,top+side*min(band*.6,5*z),w,h)
     }
     c.restore()
     for(const s of [-1,1]){
      const len=min(B*.55,band*.39*k)
      const ink=s>0?'#0d1f27':'#fffef1'
      const gloss=grad(c,x-R,cy,x+R,cy,...(side>0
       ?[ink+'90',ink+'52',ink+'cf',ink+'ab',ink+'48',ink+'db',ink+'86']
       :[ink+'66',ink+'3c',ink+'92',ink+'49',ink+'ad',ink+'40',ink+'76']))
      c.beginPath();c.ellipse(x,cy,R,B+side*s*len,0,a,a+PI)
      style(c,null,gloss,max(.65*z,band*(s>0 ? .56 : .37)*k))
     }
    }
   })
  }
  const impact=sm(t,0,.016)*(1-sm(t,.024,.156))
  if(impact>0)alpha(c,impact,()=>{
   for(let i=0;i<13;i++){
    const a=i*2.4,r=29*z*g.r(i,7),s=t/.15
    const Y=y+aspect*r*sin(a)*s-(20+g.r(i,4)*42)*4*s*(1-s)*z
    oval(c,x+cos(a)*r*s,Y,2.6*z,4.1*z,'#edffffae','#ffffff8c',z)
   }
  })
 }
 if(floater){
  const f=box(floater),midY=p.jalrekha!=null?p.jalrekha*H/100:f.y
  const d=hypot(f.x-x,(midY-y)/aspect),phase=(reach*.94*t-d)/min(b.w*.088,reach*.145)
  const lift=phase>0?sin(phase*TAU/.75)*sm(phase,0,.17)*Math.exp(-phase*.31):0
  pose(c,asPart(g,floater),[f.x,midY],0,-lift*min(f.h*.28,18*z),0,1,1)
 }
}
// 4. A rigid tip is removed once. Stretch only the short sub-apical band
// into the gap. The original base stays put and the bud never duplicates.
function sprout45(c,g,u){
 const {P,p,z,W,H}=g
 let d=unit(p.disha||[0,-1])
 if(d[0]===0&&d[1]===0)d=[0,-1]
 const A=basis(P,Math.atan2(d[1],d[0])),len=A.w
 const cap=(.5-max(.09,min(.83,p.nok??.29)))*len
 const tip=trim(A.poly,cap,1),band=max(.03*len,min((p.patti??.11)*len,(.5*len+cap)*.43))
 if(tip.length<3)return
 const head=tip.map(v=>A.world(...v))
 const room=min(...head.map(([x,y])=>min(abs(d[0])<1e-6?Infinity:(d[0]>0?W-x:x)/abs(d[0]),abs(d[1])<1e-6?Infinity:(d[1]>0?H-y:y)/abs(d[1]))))
 const dist=min((p.vridhi??.52)*len,max(0,room-3*z))*sm(u)
 if(dist<.01)return
 remove45(c,g,[head],'tip',1.8)
 const Q=trim(trim(A.poly,cap-band,1),cap+.4*z,-1).map(v=>A.world(...v))
 if(Q.length>=3)local(c,...A.o,A.a,()=>{
  c.translate(cap-band,0);c.scale(1+(dist+1.1*z)/band,1);c.translate(band-cap,0)
  c.rotate(-A.a);c.translate(-A.o[0],-A.o[1]);cut(c,g,Q)
 })
 pose(c,g,A.o,d[0]*dist,d[1]*dist,0,1,1,head)
 if(p.wajah){
  const J=asPart(g,head)
  local(c,d[0]*dist,d[1]*dist,0,()=>light45(c,{...J,m:[J.b.x,J.b.y]},u,'dhoop',.49))
 }
}
// 5. The near edge of jagah is the bank. S is in the current and its
// projection along the edge marks peak erosion. Disha points downstream.
const flow45=(t,centre)=>.10+.88*Math.exp(-((t-centre)**2)/.042)
function bank45(c,g,u){
 const {p,S,z,r,W,H}=g,P=outline45(g,p.kinara)||g.P
 const d=p.disha||g.A.ex,A=basis(P,Math.atan2(d[1],d[0])),cols=A.poly.map(([x,y])=>[y,x])
 const [px,py]=A.map(S),side=py>0?1:-1
 const centre=p.tezDhaar??max(.08,min(.92,.5+px/A.w))
 const rate=t=>flow45(t,centre)
 function edge(t,k){
  const x=(t-.5)*A.w*.99999,[l,h]=span(cols,x),y=side<0?l:h
  const n=.875+.053*sin(31*t)+.042*sin(86*t)+.029*cos(237*t)+.035*sin(409*t)
  const q=rate(t)*sm(t,0,.055)*(1-sm(t,.945,1))
  const stepNo=t*26,stagger=sin(Math.floor(stepNo)*117)*.39
  const bias=.77*k+.23*(k+.053*(sin(k*30+stagger)-sin(stagger)))
  return [x,y-side*(h-l)*q*bias*n*.85]
 }
 const rows=Array.from({length:194},(_,i)=>i/193)
 const lip=rows.map(t=>edge(t,u)),start=rows.map(t=>edge(t,0))
 const depth=max(...lip.map((q,i)=>abs(q[1]-start[i][1])))
 const offset=max(9*z,min(A.h*1.4,abs(py-edge(centre,0)[1])*.76))
 const swept=lip.concat(start.slice().reverse()).map(v=>A.world(...v))
 // Sample the same reach, upstream of the exposed margin. A continuous
 // mapping along the current keeps the upstream edge attached. The blend
 // at the original bank hides the seam without painting another river.
 const low=min(...start.map(q=>side*q[1])),high=max(...start.map(q=>side*q[1]))
 const shift=max(offset,depth+high-low+7*z)
 const current=()=>{
  if(!p.img)return
  local(c,...A.o,A.a,()=>{
   c.translate(-A.w*.5,-side*shift);c.scale(1+.37*u,1);c.translate(A.w*.5,0)
   c.rotate(-A.a);c.translate(-A.o[0],-A.o[1]);c.drawImage(p.img,0,0,W,H)
  })
 }
 inside(c,swept,()=>{
  if(p.img)current()
  else poly(c,swept,'#435854')
 })
 if(p.kinara&&p.img){
  const bandWidth=(p.dhaar??.31)*A.h
  // Overlapping translucent bands give the ripple texture a soft edge.
  for(let i=0;i<10;i++){
   const strip=start.map(([x,y])=>[x,y+side*bandWidth*(i+1)/10])
   const far=start.map(([x,y])=>[x,y-side*3*z])
   inside(c,strip.concat(far.reverse()).map(v=>A.world(...v)),()=>{
    alpha(c,.26*sm(u,.002,.17),current)
   })
  }
 }
 // In shallow water, carry broken patches of the photographed surf into
 // the fast reach. Their tangential slip follows the same local speed
 // that determines the bank retreat. No procedural white spray.
 if(p.img&&p.jhaag){
  const source=g.pt(p.jhaag)
  for(let i=0;i<19;i++){
   const v=fract(u*(.71+r(i,44)*.46)+r(i,15))
   const t=centre-.255+r(i,17)*.218+v*.34
   if(t<=0||t>=1)continue
   const [x,y]=edge(t,u),[,startY]=edge(t,0),speed=rate(t)
   const h=min(10*z,abs(y-startY)*.28+1),w=h*(1.7+r(i,7)*2.6)
   const to=A.world(x,mix(y,startY,.32+.65*r(i,2))+side*h*.6)
   const from=add(add(source,A.ex,(r(i,11)-.5)*.073*A.w),A.ey,(r(i,88)-.5)*.036*A.h)
   const patch=Array.from({length:12},(_,j)=>{
    const a=TAU*j/12,k=.65+.35*r(i,j+70)
    return add(add(from,A.ex,w*cos(a)*k),A.ey,h*sin(a)*k)
   })
   alpha(c,.83*speed*sm(u,.01,.24)*sin(PI*v),()=>pose(c,asPart(g,patch),from,to[0]-from[0],to[1]-from[1],0,1,1))
  }
 }
 // A fine strip of the original foam follows the new rim. Adjacent
 // segments meet at both endpoints, avoiding a staircase at a bend.
 if(p.img)inside(c,swept,()=>{
  for(let n=0;n<56;n++){
   const t0=n/56,t1=(n+1)/56,[x,a]=edge(t0,0),[X,b]=edge(t1,0),[,y]=edge(t0,u),[,Y]=edge(t1,u)
   const thick=min(22*z,max(abs(y-a),abs(Y-b)))
   if(thick<.5)continue
   const slope=(Y-b-y+a)/(X-x)
   const belt=[[x-.4,y],[X+.4,Y],[X+.4,Y+side*thick],[x-.4,y+side*thick]].map(v=>A.world(...v))
   inside(c,belt,()=>alpha(c,.73,()=>local(c,...A.o,A.a,()=>{
    c.transform(1,slope,0,1,0,y-a-x*slope)
    c.rotate(-A.a);c.translate(-A.o[0],-A.o[1]);c.drawImage(p.img,0,0,W,H)
   })))
  }
 })
 line(c,lip.map(v=>A.world(...v)),'#25170b55',max(1,3*z))
 for(let i=0;i<82;i++){
  const raw=u*3.3-r(i,7)*1.1
  if(raw<=0)continue
  const v=fract(raw),t=sat(centre+(r(i,4)-.5)*.68)
  if(t<.04||t>.95)continue
  const speed=rate(t),q=min(.985,t+speed*v*v*.25)
  const [x,y]=edge(t,max(0,u-v/3.3)),[X,Y]=edge(q,u),[,outer]=edge(q,0)
  const rad=sm(u,0,.15)*min(A.h*.070,z*(4+14*r(i,8)))*(.45+.8*speed)*(1-.55*v)
  if(rad<.4||abs(outer-Y)<rad)continue
  const source=A.world(x,y-side*rad*1.35)
  const reach=outer+(p.kinara?side*A.h*.24:0)
  const dst=A.world(X,mix(Y,reach,min(.94,v*.98+.035)))
  const shard=Array.from({length:6},(_,j)=>{
   const a=TAU*j/6,d=rad*(.54+.52*r(j,23+i))
   return [source[0]+cos(a)*d,source[1]+sin(a)*d]
  })
  alpha(c,1-sm(v,.50,1),()=>{
   pose(c,asPart(g,shard),source,dst[0]-source[0],dst[1]-source[1],v*4,1,1)
  })
 }
 if(p.wajah&&!p.wajah.hai)light45(c,g,u,'zor',.38)
}
// 6a. The base is fixed. Rows share a single compression map. Attachments
// are in the same object frame and do not inherit an independent pivot.
function press45(c,g,u){
 const {p,P,b,z}=g
 let d=unit(sub(g.S,g.m))
 if(!p.srot||abs(d[0])+abs(d[1])<1e-6)d=[0,-1]
 else if(abs(d[0])<.13)d=[0,Math.sign(d[1])]
 if(abs(d[1])<.13&&abs(d[0])>.9)d=[Math.sign(d[0]),0]
 const A=basis(P,Math.atan2(d[1],d[0])+PI/2)
 const k=sm(u,.038,.95),sy=1-(p.dabav??.36)*k
 const push=A.h*(1-sy),B=basis(P,A.a+PI/2)
 const extra=p.juda||p.saath||[]
 const pieces=(Array.isArray(extra?.[0]?.[0])?extra:[extra]).map(q=>outline45(g,q)).filter(Boolean)
 const force=outline45(g,p.haath)
 if(k<.0001){light45(c,g,u,'haath');return}
 const erased=[P,...pieces,force].filter(Boolean).map(q=>{
  const b=box(q)
  return q.map(([x,y])=>[x+9*z*(x-b.x)/b.w,y+10*z*(y-b.y)/b.h])
 })
 if(force&&p.kalai!=null){
  const F=box(force)
  erased.push([[F.l,force[0][1]],[F.l,0],[F.r+12*z,0],[F.r+12*z,13*z],[F.l+F.w*.59,F.b*.87],[F.l+F.w*.36,F.b*.68]])
 }
 if(force&&p.danda!=null&&p.danda>.36){
  const F=box(force)
  erased.push([[F.l,0],[F.r,0],[F.r,F.b+24*z],[F.l,F.b+24*z]])
 }
 remove45(c,g,erased,'press',3.6)
 const sx=q=>1+(p.fulaav??.222)*k*(1-.73*q*q)
 const adjust=y=>A.h*.5+(y-A.h*.5)*sy
 const q=adjust(A.h*.5)
 local(c,...A.o,A.a,()=>oval(c,0,q,A.w*.33*sx(.93),min(8*z,A.h*.034),'#0f030022'))
 slices(c,g,B,Math.max(46,Math.min(160,Math.ceil(A.h/3.7))),y=>{
  c.translate(adjust(y),0);c.scale(sy,sx(2*y/A.h));c.translate(-y,0)
 })
 for(const Q of pieces){
  const J=asPart(g,Q),v=A.map([J.b.x,J.b.y]),s=sx(2*v[1]/A.h)
  local(c,...A.o,A.a,()=>{
   c.translate(0,push*.5);c.scale(s,sy);c.rotate(-A.a);c.translate(-A.o[0],-A.o[1]);cut(c,J)
  })
 }
 if(force){
  const J=asPart(g,force),h=J.b.h,travel=push*(p.anupatBal??1)
  // Keep the top of a cropped press connected to the edge of the photo.
  if(J.b.t<3*z&&abs(A.a)<.08){
   local(c,0,J.b.t,0,()=>{
    if(p.kalai!=null){
     // Keep the fingers against the subject. Lift the forearm about
     // the wrist until its cropped end exits the frame at the top.
     const x=p.kalai*g.W/100
     const joint=b.x+.24*b.w,dy=travel*.98,tip=dy*.09
     c.save();c.beginPath();c.rect(0,0,joint+.65,g.H);c.clip()
     c.transform(1,-tip/(joint-b.x),0,1,0,dy+joint*tip/(joint-b.x))
     cut(c,J);c.restore()
     c.beginPath();c.rect(joint,0,g.W-joint,g.H);c.clip()
     const skew=.29*dy/max(1,x-joint)
     c.transform(1,-skew,0,1,0,dy+joint*skew)
     if(p.img){
      // Continue the cropped forearm along its axis with a reflected
      // sliver of the same skin. The fingers retain their original pose.
      const [L,R]=span(force,J.b.t+1.1*z)
      if(R>L){
       const height=dy+2*z
       c.save()
       c.transform(1,0,2.35,-1,0,1.4*z)
       c.drawImage(p.img,L*g.iw/g.W,0,(R-L)*g.iw/g.W,5*z*g.ih/g.H,L,0,R-L,height)
       c.restore()
      }
     }
    }else if(p.danda!=null){
     const h0=max(.1,J.b.t+(J.b.b-J.b.t)*p.danda)
     c.save();c.beginPath();c.rect(0,0,g.W,h0+travel+1);c.clip()
     if(J.b.w>g.W*.93&&p.img){
      // A wide wooden platen slides as a rigid body. Continue the top
      // grain above the frame instead of stretching its thickness.
      const tileHeight=min(1.65*h0,h0+14*z)
      for(let y=travel+h0;y>0;y-=tileHeight){
       c.drawImage(p.img,0,0,g.iw,h0*.82*g.ih/g.H,0,y-tileHeight-.5,g.W,tileHeight+.8)
      }
     }else{c.scale(1,1+travel/h0);cut(c,J)}
     c.restore()
     c.beginPath();c.rect(0,h0+travel,g.W,h-h0+1);c.clip();c.translate(0,travel)
    }else c.scale(1,1+travel/h)
    c.translate(0,-J.b.t);cut(c,J)
   })
  }else pose(c,J,[0,0],A.ey[0]*travel,A.ey[1]*travel,0,1,1)
 }else{
  const contact=A.world(0,-A.h*.5+push)
  if(p.wajah?.hai===false)halo(c,...contact,min(130*z,b.w*.4),'#24120755','#24120700')
  else if(p.wajah)halo(c,...contact,min(66*z,b.w*.23),'#150f082b','#150f0800')
 }
}
// Fade a source strip on all four sides instead of leaving a rectangular
// edge. Used only on backgrounds with visible fine texture.
function feather45(c,g,tag,x,y,w,h,rects,fall=.22){
 if(w<=0||h<=0||!g.p.img)return
 const cached=plates45.get(g.cacheKey)
 const key=JSON.stringify([x,y,w,h,rects,fall])
 const saved=cached?.parts[tag]
 let q=saved?.key===key?saved.tile:null
 if(!q){
  q=canvas45(c,Math.ceil(w),Math.ceil(h))
  if(!q)return
  const a=q.getContext('2d')
  for(const [sx,sy,sw,sh,amt] of rects){
   if(sw<=0||sh<=0)continue
   a.globalAlpha=amt
   a.drawImage(g.p.img,sx*g.iw/g.W,sy*g.ih/g.H,sw*g.iw/g.W,sh*g.ih/g.H,0,0,w,h)
  }
  a.globalAlpha=1;a.globalCompositeOperation='destination-in'
  for(const [X,Y] of [[w,0],[0,h]]){
   const r=a.createLinearGradient(0,0,X,Y)
   r.addColorStop(0,'#0000');r.addColorStop(fall,'#000');r.addColorStop(1-fall,'#000');r.addColorStop(1,'#0000')
   a.fillStyle=r;a.fillRect(0,0,w,h)
  }
  if(cached)cached.parts[tag]={key,tile:q}
 }
 c.drawImage(q,x,y,w,h)
}
// 6b. A tap, a continuous crack front, then two complementary pieces.
// Only real pixels from the tool mask move when the source is visible.
function fracture45(c,g,u){
 const {P,S,A,z,p,r}=g
 const q=A.map(S),from=q[1]>0?1:-1,s=max(-.39,min(.39,q[0]/A.w))*A.w
 const f=sm(u,.244,.57),v=sm(u,.57,.92)
 const toolMask=outline45(g,p.hathoda)
 const shade=outline45(g,p.chotChhaya)
 // Repair only the contact shadow that was baked into the still. Borrow
 // both neighbouring strips on the very same row of the photographed solid.
 const contact=()=>{
  if(!p.img||!shade)return
  const b=box(shade),w=min(b.w*.64,b.l-3*z,g.W-b.r-3*z)
  if(w<=0)return
  inside(c,shade,()=>{
   for(let side of [-1,1]){
    const from=side<0?b.l-w-2*z:b.r+2*z
    alpha(c,side<0?1:.48,()=>c.drawImage(p.img,from*g.iw/g.W,b.t*g.ih/g.H,w*g.iw/g.W,b.h*g.ih/g.H,b.l,b.t,b.w,b.h))
   }
  })
 }
 const trace=Array.from({length:24},(_,i)=>{
  const y=from*A.h*(.54-1.10*i/23)
  return A.world(s+(r(i,5)-.5)*min(A.h*.107,A.w*.052)+A.h*.027*sin(i*.63),y)
 })
 if(v>0||toolMask){
  const F0=toolMask&&box(toolMask)
  const sets=[v>0?P:null,toolMask&&toolMask.map(([x,y])=>[x+(x-F0.x)*.33,y])]
  remove45(c,g,sets,'break',5.2)
  if(!p.saaf&&p.img&&abs(A.a)<.08){
   // Blend native texture from above and the two sides into the newly
   // exposed centre, with short mirrored samples near the contact.
   const B=g.b,F=toolMask&&box(toolMask),l=F?F.l:B.x-B.w*.09,h=F?F.r:B.x+B.w*.09
   const tx=max(0,l-24*z),ty=max(0,B.t-A.h*.42)
   if(F){
    // Use both unoccluded sides above the original impact. The denser
    // near-tool shadow belongs to the hand tool and moves with it.
    const a=max(0,F.l-.58*F.w),width=min(g.W-a,2.16*F.w)
    const y=max(0,F.b-.35*g.H),height=B.t-y+.14*F.h
    const ww=width*.67
    if(height>0&&a>ww&&g.W-a>width+ww){
     c.save();c.beginPath();c.rect(0,0,g.W,B.t);c.clip()
     feather45(c,g,'anvil',a,y,width,height,[[a-ww,y,ww,height,1],[a+width,y,ww,height,.46]],.155)
     c.restore()
    }
   }
   if(v>0&&ty>0&&l>0&&h<g.W){
    if(F&&B.t>36*z){
     for(const sign of [-1,1]){
      const w0=B.w*.34,left=B.x+(sign<0?-.53:.19)*B.w
      feather45(c,g,'edge'+sign,left,B.t-.068*B.h,w0,.38*B.h,
       [[left,B.t-.32*B.h-10*z,w0,.29*B.h,.9]],.16)
     }
    }
    const source=max(0,tx-(h-l)*1.6),sw=min(tx-source,max(18*z,h-l+29*z))
    if(sw>0){
     const lines=3
     inside(c,P,()=>alpha(c,.82,()=>{
      for(let j=0;j<lines;j++){
       const y=B.t+B.h*j/lines
       if(B.t-ty>10*z)c.drawImage(p.img,source*g.iw/g.W,ty*g.ih/g.H,sw*g.iw/g.W,(B.t-ty-10*z)*g.ih/g.H,B.x-B.w*.2,y,B.w*.40,B.h/lines+1)
      }
     }))
    }
   }
  }
 }
 if(v<=0){
  if(shade)inside(c,P,contact)
  if(!toolMask)light45(c,g,u,'zor',1-sm(u,.25,.46))
  if(f>0)inside(c,P,()=>{
   growLine(c,trace,f,'#fff4d093',6*z);growLine(c,trace,f,'#251a18',3.7*z)
   for(const i of [5,10,16]){
    const dest=add(add(trace[i],A.ex,(i%2?1:-1)*.18*A.h),A.ey,-from*A.h*.115)
    growLine(c,rough(g,trace[i],dest,i,6),step(f,i/23,i/23+.19),'#211511db',2*z)
   }
  })
 }else for(const k of [-1,1]){
  const region=[A.world(s,from*A.h),...trace,A.world(s,-from*A.h),A.world(k*A.w,-from*A.h),A.world(k*A.w,from*A.h)]
  const pivot=A.world(k*A.w*.25,0),dest=add(add(pivot,A.ex,k*A.w*.074*v),A.ey,-from*A.h*.051*v)
  const draw=shadow=>local(c,dest[0],dest[1]+(shadow?6*z:0),k*v*.134,()=>{
   c.translate(-pivot[0],-pivot[1])
   inside(c,region,()=>inside(c,P,()=>{
    if(shadow){poly(c,P,'#0f070546');return}
    original(c,g);contact();line(c,trace,k>0?'#ffecc38e':'#150b08bb',5*z)
   }))
  })
  draw(true);draw(false)
 }
 if(toolMask){
  const J=asPart(g,toolMask)
  const raise=min(.27*A.h,.12*g.H)*(sm(u,0,.15)-sm(u,.15,.24)+1.14*sm(u,.25,.52))
  if(shade){
   const b=box(shade),visibility=1-sm(raise,0,A.h*.29)
   alpha(c,visibility,()=>oval(c,b.x,b.y,b.w*.49,b.h*.38,'#140d0baa'))
  }
  pose(c,J,[0,0],A.ey[0]*raise*from,A.ey[1]*raise*from,0,1,1)
 }
}
// 7. Nearest point on the actual silhouette to the supplied pole. Translation
// moves this point to the pole exactly, even if the centreline misses it.
function touch45(P,S){
 let d=Infinity,pt=S
 for(let i=0;i<P.length;i++){
  const a=P[i],v=sub(P[(i+1)%P.length],a),b=add(a,v,sat(dot(sub(S,a),v)/max(1e-8,dot(v,v))))
  const w=hypot(b[0]-S[0],b[1]-S[1])
  if(w<d){pt=b;d=w}
 }
 return contains(P,...S)?[0,0]:sub(S,pt)
}
function magnet45(c,g,u){
 const {p,P,S,z,b}=g,v=touch45(P,S),k=attraction(u)
 if(k<=0)return
 const x=v[0]*k,y=v[1]*k,hole=outline45(g,p.chhed)
 const blur=p.puraniChhaya??max(11,b.h*.26/z)
 const margin=blur*z
 const shade=P.map(([x,y])=>[x+(x-b.x)*margin*.76/b.w,y+margin*.45+(y-b.y)*margin*1.32/b.h])
 remove45(c,g,[shade],'metal',4.5)
 if(p.img&&!p.saaf){
  // Blend the two closest clean strips across a larger shadow footprint.
  const w=b.w+2.9*margin,h=b.h+2.65*margin
  const l=b.x-w*.5,t=b.y-.5*h+.49*margin
  const a=t-.49*h,B=t+h*.96
  if(a>=0&&B+.55*h<=g.H){
   feather45(c,g,'shadow',l,t,w,h,[[l,a,w,.50*h,1],[l,B,w,.55*h,.45]],.23)
  }
 }
 if(p.wajah?.hai===false)halo(c,...S,min(122*z,b.h*2),'#16100b49','#16100b00')
 local(c,x,y,0,()=>{
  oval(c,b.x-2*z,b.y+6*z,b.w*.55,b.h*.52,'#0f0b0c28')
  if(hole){path(c,P);c.moveTo(...hole[0]);for(const v of hole.slice(1))c.lineTo(...v);c.closePath();c.clip('evenodd')}
  c.shadowColor='#120b0a6f';c.shadowOffsetY=z*4;c.shadowBlur=6*z
  poly(c,P,'#13080438')
  c.shadowColor='transparent';cut(c,g)
 })
}
const photoPaths={ubalna:simmer45,pighalna:melt45,ugna:sprout45,nadi_ka_kataav:bank45,dabna:press45,tootna:fracture45,chumbak_kheenchna:magnet45}

function original(c,g){
 if(g.p.img){
  const l=max(0,g.b.l-2),t=max(0,g.b.t-2)
  const w=min(g.W,g.b.r+2)-l,h=min(g.H,g.b.b+2)-t
  if(w>0&&h>0)c.drawImage(g.p.img,l*g.iw/g.W,t*g.ih/g.H,w*g.iw/g.W,h*g.ih/g.H,l,t,w,h)
 }
 else poly(c,g.P,g.C.main)
}
// Erase the old silhouette without copying another full object. In the demo
// the plate is captured before the object. Otherwise copy a small clean patch.
function clearOld(c,g){
 const {b,P,p,pt,W,H,iw,ih,z}=g,pad=max(1,2.6*z)
 if(p.pooraSaaf && p.saaf){if(!p.aadharSaaf)c.drawImage(p.saaf,0,0,W,H);return}
 const Q=P.map(([x,y])=>V(x+pad*2*(x-b.x)/b.w,y+pad*2*(y-b.y)/b.h))
 inside(c,Q,()=>{
  if(p.saaf){c.drawImage(p.saaf,0,0,W,H);return}
  if(!p.img){c.fillStyle=p.fond||'#e6ede9';c.fillRect(0,0,W,H);return}
  const d=pt(p.deewar||[b.x<W/2?94:6,min(94,max(6,b.y*100/H))])
  let w=min(b.w, W*.075),v=min(b.h,H*.13)
  if(!p.deewar){w=min(w,W*.045);v=min(v,H*.085)}
  // Preserve the horizon and horizontal texture when there is an empty
  // strip beside a large object. Prefer the clean side chosen by deewar.
  if((b.w>W*.12||!p.deewar)&&max(b.l,W-b.r)>W*.055){
   let right=d[0]>b.x
   if((right?W-b.r:b.l)<W*.05)right=!right
   const available=(right?W-b.r:b.l)-pad*3
   w=min(b.w+pad*2,available,W*.19)
   const l=right?b.r+pad*3:0,r=right?W:b.l-pad*3
   const x=max(l,min(r-w,d[0]-w*.5))
   const top=max(0,b.t-pad),height=min(H,b.b+pad)-top
   if(w>0&&height>0){c.drawImage(p.img,x*iw/W,top*ih/H,w*iw/W,height*ih/H,b.l-pad,top,b.w+pad*2,height);return}
  }
  const x=max(0,min(W-w,d[0]-w/2)),y=max(0,min(H-v,d[1]-v/2))
  c.drawImage(p.img,x*iw/W,y*ih/H,w*iw/W,v*ih/H,b.l-pad,b.t-pad,b.w+2*pad,b.h+2*pad)
 })
}
function cut(c,g,P=g.P){inside(c,P,()=>original(c,g))}
function pose(c,g,pivot,dx,dy,rot,sx,sy,P=g.P){
 local(c,pivot[0]+dx,pivot[1]+dy,rot,()=>{c.scale(sx,sy);c.translate(-pivot[0],-pivot[1]);cut(c,g,P)})
}
function sun(c,g,u,cold=false){
 if(g.p.look==='photo')return
 const {S:[x,y],m:[X,Y],z,D}=g,d=unit([X-x,Y-y]),v=[-d[1],d[0]],R=32*z
 const q=sm(u,0,.12),color=cold?'#c1f4ff':'#fff6ab'
 alpha(c,q,()=>{
  poly(c,[add([x,y],v,-R*.65),add([x,y],v,R*.65),add([X,Y],v,D*.66),add([X,Y],v,-D*.66)],
    grad(c,x,y,X,Y,color+'bb',color+'45',color+'00'))
  halo(c,x,y,4*R,cold?'#a7f7ffdd':'#ffbe39d9',cold?'#81e6ff00':'#ffb71400')
  if(cold){flake(c,x,y,R,'#207fa9',7*z);flake(c,x,y,R,'#e7feff',3.6*z)}
  else{
   for(let i=0;i<12;i++){
    const a=i*PI/6,dir=V(cos(a),sin(a));line(c,[add([x,y],dir,R*1.25),add([x,y],dir,R*(i%2?1.47:1.72))],'#fffbcc',3*z)
   }
   disk(c,x,y,R,grad(c,x,y-R,x,y+R,'#ffffe2','#ffed8e','#ffb336'),'#fffed6',2*z)
  }
 })
}
function flake(c,x,y,r,color,w){
 c.beginPath()
 for(let i=0;i<6;i++){
  const d=V(cos(i*PI/3),sin(i*PI/3)),v=[-d[1],d[0]]
  c.moveTo(x,y);c.lineTo(...add([x,y],d,r))
  for(const k of [-1,1]){c.moveTo(...add([x,y],d,.53*r));c.lineTo(...add(add([x,y],d,.78*r),v,.22*k*r))}
 }
 style(c,null,color,w)
}
function drop(c,x,y,r,stretch=1){
 const h=r*stretch
 oval(c,x+.10*r,y+.21*h,r,h,'#0e456951')
 oval(c,x,y,r,h,grad(c,x,y-h,x,y+h,'#106790ae','#9dddf0c8','#eefffff0'),'#c9f7ff',min(1.45,r*.12))
 oval(c,x-r*.29,y-.42*h,r*.34,r*.18,'white',null,1,-.55)
}
function pool(c,g,u,x,y,r){
 if(u<=0)return
 const z=g.z,w=r*sqrt(u),h=max(2*z,min(.19*r,31*z))*sqrt(u)
 oval(c,x,y+h*.24,w*1.02,h,'#13375a3d')
 oval(c,x,y,w,h,grad(c,x,y-h,x,y+h,'#51bad7b8','#89def1dc','#259fc9db'),'#cdfdff',2*z)
 for(let i=0;i<5;i++){
  const k=g.r(i,3),a=x+w*(k*1.5-.75),b=y+.6*h*sin(i*7)
  oval(c,a,b,w*(.02+.095*g.r(i,5)),h*.053,'#efffffef')
 }
}
function burner(c,g,u){
 if(g.p.look==='photo')return
 const {b,z,S}=g
 const x=S[0],y=S[1],w=max(38*z,min(115*z,b.w*.26))
 alpha(c,sm(u,0,.12),()=>{
  halo(c,x,y-28*z,w*1.56,'#ff9e318c','#ff7b1000')
  for(let i=-4;i<5;i++){
   const xx=x+i*w*.2,hh=(30+14*sin(45*u+i*3.7)+12*g.r(i,3))*z
   c.beginPath();c.moveTo(xx-w*.1,y);c.quadraticCurveTo(xx-w*.17,y-hh*.38,xx+sin(i+u*35)*8*z,y-hh)
   c.quadraticCurveTo(xx+w*.17,y-hh*.3,xx+w*.1,y);c.closePath()
   style(c,grad(c,xx,y,xx,y-hh,'#28bdee','#fff597','#fc781e'))
  }
  rect(c,x-w,y,2*w,20*z,7*z,grad(c,x,y,x,y+20*z,'#4f6479','#16324b'))
 })
}
function ripple(c,x,y,r,z,a=1){
 alpha(c,a,()=>{oval(c,x,y,r,r*.23,null,'#e2ffff',2*z);oval(c,x,y,r*.56,r*.12,null,'#ddfaff',z)})
}
// 01. The illuminated edge recedes first. A lower anchor keeps the base put.
function meltShape(g,u){
 const {P,b,S}=g, k=sm(u,.055,1),side=max(-1,min(1,(S[0]-b.x)/(.5*b.w)))
 const below=S[1]>b.b,base=b.b
 const sx=1-.37*k,sy=1-(below?.48:.71)*k, dx=-side*b.w*.137*k
 let Q=P.map(([x,y])=>[b.x+(x-b.x)*sx+dx-side*.046*k*b.w*(b.b-y)/b.h,base+(y-b.b)*sy])
 // Lose the sharp corners and cut back the lit side first.
 const B=box(Q)
 Q=Q.map(([x,y])=>{
  const nx=2*(x-B.x)/B.w,ny=2*(y-B.y)/B.h
  const v=max(1,hypot(nx,ny)),loss=(1-1/v)*.95*sqrt(k)
  return [mix(x,B.x,loss)-(below?nx*max(0,ny)*k*B.w*.14:0),mix(y,B.y,loss)+(below?0:B.h*.12*k*(1+side*nx)*max(0,-ny))]
 })
 return {sx,sy,dx,Q,k,base,side}
}
function rounded(c,Q,r){
 c.beginPath();const end=mid(Q[0],Q.at(-1));c.moveTo(...end)
 Q.forEach((v,i)=>{const to=mid(v,Q[(i+1)%Q.length]);c.arcTo(...v,...to,min(r,.77*norm(sub(v,to)),.39*norm(sub(v,Q[(i+Q.length-1)%Q.length]))))})
 c.closePath()
}
register('pighalna',['srot','deewar'],(c,g,u)=>{
 const {b,S,z}=g,{sx,sy,dx,Q,k,base,side}=meltShape(g,u),a=box(Q),d=min(15*z,a.w*.12)
 clearOld(c,g)
 oval(c,a.x,b.b-12*z,a.w*.52,min(a.w*.083,27*z),'#11455d32')
 pool(c,g,sm(u,.17,1),b.x,b.b+6*z,.78*b.w+38*z)
 c.save();rounded(c,Q,k*min(a.w,a.h)*.62);c.clip()
 c.save();c.translate(b.x+dx,base);c.scale(sx,sy)
 c.transform(1,0,side*.046*k*b.w/(b.h*sx),1,0,0)
 c.translate(-b.x,-b.b);original(c,g);c.restore()
 halo(c,mix(a.x,S[0],.12),S[1]>b.b?a.b:a.t,a.h*.8,'#fff7cb88','#fff7ce00')
 c.restore()
 rounded(c,Q,k*min(a.w,a.h)*.62);style(c,null,'#e5ffffcf',(1+k*3)*z)
 sun(c,g,u)
 for(let i=0;i<4;i++){
  const v=(u-.05-i*.046)*2.15;if(v<0)continue
  const f=fract(v),y=a.t+a.h*(.21+.14*i),[l,r]=span(Q,y)
  const sg=(i%2?-1:1)*(S[0]<b.x?-1:1),x=sg>0?r:l,run=sm(f,0,.55)
  const rr=d*(.63+g.r(i,5)*.34)*sm(f,0,.4),yy=mix(y,b.b+4*z,step(f,.48,.87)**2)
  if(f<.87){
   const xx=x+sg*(.15+run*.7)*d
   if(f<=.55)line(c,[[x-sg*d*.39,y-d],[xx,yy]],'#d7fbffc9',rr*.79+.01)
   drop(c,xx,yy,rr,1.18+run*.21)
  }else ripple(c,x,b.b+6*z,(f-.87)*245*z,z,(1-f)/.13)
 }
})
// 02. Sweep a corrugated front away from the cold face.
register('jamna',['srot'],(c,g,u)=>{
 const {P,S,m,z,r}=g,n=norm(sub(m,S))<=1?[1,0]:unit(sub(m,S)),v=[-n[1],n[0]]
 const X=P.map(p=>dot(p,n)),Y=P.map(p=>dot(p,v)),l=min(...X),h=max(...X),a=min(...Y),b=max(...Y)
 const point=(x,y)=>add([n[0]*x,n[1]*x],v,y)
 const x=mix(l-.04*(h-l),h+.08*(h-l),u),edge=[]
 for(let i=0;i<=32;i++)edge.push(point(x+(r(i,2)-.5)*.085*(h-l),mix(a,b,i/32)))
 inside(c,P,()=>{
  inside(c,[point(l-10,a),...edge,point(l-10,b)],()=>{
   c.fillStyle=grad(c,...point(l,a),...point(h,a),'#b7eff8dd','#8dd9f6cf','#d3fcffb5')
   c.fillRect(g.b.l,g.b.t,g.b.w,g.b.h)
   for(let i=0;i<14;i++){
    const t=mix(l,h,r(i,3)),y=mix(a,b,r(i,5)),size=(.09+.2*r(i,7))*min(b-a,h-l)
    poly(c,[point(t,y),point(t+size,y+.5*size),point(t+size*.33,y+size)],i%2?'#ffffff39':'#277bb529','#f3ffff65',z)
    if(i%2)flake(c,...point(t,y),size*.55,'#f1ffffd4',1.6*z)
   }
  })
  line(c,edge,'#d6fdffba',9*z);line(c,edge,'white',2*z)
  for(let i=1;i<32;i+=3)flake(c,...edge[i],min(26*z,.085*(b-a))*(.5+r(i,7)), '#ecffff',2*z)
 })
 sun(c,g,u,true)
})
function bubble(c,x,y,r,z,fade){
 if(r<=0)return
 oval(c,x,y,r,r*1.04,grad(c,x,y-r,x,y+r,'#f4feffbd','#58c1df33','#00669750'),'#e1fbff',min(2*z,r*.26))
 c.beginPath();c.arc(x,y,.73*r,3.63,5.10);style(c,null,'#ffffff',min(2.6*z,r*.24))
}
function rise(q){return {y:q*(.54+.46*q),r:.28+.72*q}}
register('ubalna',['srot'],(c,g,u)=>{
 const {b,z,P,r,D,S}=g;burner(c,g,u)
 inside(c,P,()=>{
  const k=sm(u,.04,.7)
  halo(c,S[0],b.b,min(237*z,min(b.w,b.h)*.85),'#ffbd4a8a','#ffaa1300')
  for(let i=0;i<32;i++){
   const t=(u-.02-r(i,5)*.48)*(1.75+.99*r(i,7));if(t<=0)continue
   const f=fract(t),q=rise(f),y=b.b-b.h*(.019+q.y*.953),lim=span(P,y),w=lim[1]-lim[0]
   const size=min(.17*D,23*z)*q.r*(.43+.84*r(i,11))
   let x=mix(...lim,.09+.82*r(i,4))
   x=mix(x,max(lim[0],min(lim[1],S[0])),.42*(1-f)**3)
   x+=sin(16*f+i)*min(w*.033,6*z)
   bubble(c,x,y,size,z)
   if(f>.95)ripple(c,x,y,size*1.85,z)
  }
  for(let i=0;i<4;i++){
   const pts=[]
   for(let j=0;j<=32;j++)pts.push([b.l+j*b.w/32,b.t+z*(7+i*6+5*k*sin(j*.47+i+u*48))])
   line(c,pts,'#e9ffff8c',1.8*z)
  }
 })
})
// 04. Three small droplets share one centroid. Their area adds on contact.
function dew(q){
 const f=sm(q,.22,.53);return {gap:1-f,fall:step(q,.57,1)**1.55,area:sm(q,0,.26)}
}
register('boond_banna',['srot'],(c,g,u)=>{
 const {b,z,r,P,D,S}=g
 sun(c,g,u,true)
 inside(c,P,()=>{
  halo(c,...S,min(max(b.h,b.w),490*z),'#a9ecffab','#a9ecff00')
  for(let i=0;i<14;i++){
   const t=(u-.34*r(i,1))*(1.07+.47*r(i,3));if(t<=0)continue
   const y0=b.t+b.h*(.09+.66*r(i,4)),k0=.1+.8*r(i,6)
   const size=min(15*z,D*.125)*(.57+.76*r(i,7)),q=dew(t)
   const y=y0+q.fall*(b.b-y0+size*3),x=within(P,min(b.b-.01,y),k0)
   if(t>1)continue
   const w=size*sqrt(q.area)
   if(t<.53){
    for(let j=0;j<3;j++){const a=j*TAU/3+i;drop(c,x+cos(a)*size*1.56*q.gap,y+sin(a)*size*1.56*q.gap,w)}
   }else{
    const pts=[]
    for(let j=0;j<9;j++){const v=mix(y0,y,j/8);pts.push([within(P,min(v,b.b-.01),k0),v])}
    if(t>.57)line(c,pts,'#cefaff50',w*.86)
    drop(c,x,y,w*sqrt(3),1+.28*q.fall)
   }
  }
 })
})
function growLine(c,P,u,color,w){
 if(u<=0)return
 const n=(P.length-1)*sat(u),i=Math.floor(n),part=P.slice(0,i+1)
 if(i<P.length-1)part.push(mid(P[i],P[i+1],n-i))
 line(c,part,color,w)
}
function rough(g,a,b,k,n=8){
 const d=sub(b,a),v=unit([-d[1],d[0]])
 return Array.from({length:n+1},(_,i)=>add(mid(a,b,i/n),v,(i&&i<n?(g.r(k,i)-.5):0)*norm(d)*.12))
}
register('sookh_kar_phatna',['srot'],(c,g,u)=>{
 const {A,P,b,z,r}=g
 sun(c,g,u)
 inside(c,P,()=>{
  alpha(c,sm(u,0,.64)*.49,()=>poly(c,P,'#ffe1a5'))
  local(c,...A.o,A.a,()=>{
   const w=A.w,h=A.h,N=min(10,max(3,Math.round(2.9*w/h))),pts=[]
   for(let i=0;i<=N;i++)pts.push([(i/N-.5)*w,(r(i,2)-.5)*h*.36])
   for(let i=0;i<N;i++){
    const start=.19+(A.map(g.S)[0]>0?N-i-1:i)/N*.39,f=step(u,start,start+.215)
    const crack=(a,b,n,k,weight)=>{
     const P=rough(g,a,b,n,8)
     growLine(c,P,k,'#fff1c6',weight*1.52)
     growLine(c,P,k,'#512d1d',weight)
    }
    crack(pts[i],pts[i+1],i,f,(.6+5.3*f)*z)
    for(const dir of [-1,1]){
     const q=step(u,start+.13,start+.38),a=pts[i],dst=add(a,[(r(i,11+dir)-.25)*w/N,dir*h*.66])
     crack(a,dst,i+21*dir,q,(.65+3.9*q)*z)
     const j=rough(g,a,dst,i+21*dir)[4]
     crack(j,add(j,[w/N*.54,dir*h*.19]),i+92,step(q,.57,1),2*z)
    }
   }
  })
 })
})
// 06. Move the rubbing pad along the solid, with heat only on its contact path.
function slider(u){return .305*sin(u*TAU*3.25)}
function shoe(c,x,y,w,h,z,up=1){
 local(c,x,y,up<0?PI:0,()=>{
  rect(c,-w/2,-h,w,h,5*z,grad(c,0,-h,0,0,'#fdd991','#dd863d','#bd592c'),'#8f431e',z)
  rect(c,-w/2, -7*z,w,8*z,2*z,'#334451')
  for(let i=1;i<6;i++)line(c,[[(i/7-.5)*w,-h+5*z],[(i/7-.5)*w+5*z,-11*z]],'#78341e86',2.3*z)
 })
}
register('ragad_se_garam',['srot'],(c,g,u)=>{
 const {A,S,z,P}=g,side=A.map(S)[1]>0?1:-1,w=min(138*z,A.w*.31)
 let x=A.w*slider(u)
 const perp=A.poly.map(q=>[q[1],q[0]]),contact=v=>span(perp,v)[side>0?1:0]
 const y=contact(x)
 inside(c,P,()=>{
  local(c,...A.o,A.a,()=>{
   for(let j=0;j<6;j++){
    const f=max(0,u-j*.033),s=A.w*slider(f),h=contact(s)
    if(f>0)alpha(c,sm(u,0,.55)*(.77-.093*j),()=>halo(c,s,h,min(w*.96,A.h*.68),'#ff4400f5','#ff420000'))
   }
   line(c,[[x-w*.46,y],[x+w*.46,y]],'#ffdc6e',6*z*sm(u,0,.3)+.05)
  })
 })
 if(g.p.look==='photo')return
 local(c,...A.o,A.a,()=>{shoe(c,x,y,w,50*z,z,-side)
  for(let i=-1;i<2;i++){
   const X=x+i*w*.24,Y=y+side*57*z
   const pts=Array.from({length:10},(_,j)=>[X+4*z*sin(u*32+j*.73),Y+side*j*4*z])
   growLine(c,pts,sm(u,.22,.68),'#ff6e29',3*z)
  }
 })
})
// 07. A shrinking grain with an outward cloud of solvated material.
register('ghulna',['deewar'],(c,g,u)=>{
 const {b,z,r,C,P}=g,t=sm(u,.02,1),k=Math.cbrt(max(0,1-t)),R=min(max(b.w,b.h),g.W*.16)
 clearOld(c,g)
 const x=b.x,y=b.b-.5*b.h*k
 if(g.p.paani){path(c,g.p.paani.map(g.pt));c.clip()}
 else if(g.p.look!=='photo'){
  // If the caller omitted a solvent outline, supply a translucent bath.
  // No grains are placed above its surface or outside the vessel.
  const left=max(0,b.l-.40*R),right=min(g.W,b.r+.40*R),bottom=min(g.H,b.b+18*z),top=max(0,b.t-.51*R)
  rect(c,left,top,right-left,bottom-top,5*z,'#39bfea3f','#bbf0ffe0',2*z)
  line(c,[[left,top],[right,top]],'#e9ffff',3*z)
  c.beginPath();c.rect(left,top,right-left,bottom-top);c.clip()
 }
 // Keep the most concentrated layer along the grain's actual perimeter.
 // A broad, fainter halo represents material which has travelled farther.
 const d=min(b.w,b.h),width=min(34*z,d*.33)
 alpha(c,t**.35*.47,()=>halo(c,x,y-R*t*.42,R*(.7+t*.88),C.main,'#9486ed00'))
 if(k>.002){
  const q=P.map(([X,Y])=>[x+(X-x)*k,b.b+(Y-b.b)*k])
  const intensity=sm(u,.035,.35)*(1-.51*t)
  for(const [w,v] of [[2.6,.13],[1.8,.21],[1.15,.27],[.65,.39]]){
   alpha(c,intensity*v,()=>poly(c,q,null,C.main,width*w*(.6+.4*k)))
  }
 }
 for(let i=0;i<95;i++){
  const born=r(i,3)*.96;if(born>u)continue
  const age=u-born,theta=TAU*r(i,5)
  // New motes emerge from the present boundary, including on narrow grains.
  const v=r(i,14)*P.length,j=Math.floor(v),edge=mid(P[j],P[(j+1)%P.length],v-j)
  const outward=unit(sub(edge,[b.x,b.y]))
  const reach=(.03+sqrt(age))*(.21+r(i,9))*R
  const xx=x+(edge[0]-x)*k+outward[0]*reach+cos(theta)*reach*.68
  const yy=b.b+(edge[1]-b.b)*k+outward[1]*reach+sin(theta)*reach*.68-age*R*.42
  const size=max(2*z,4.7*z*(1-age))*(.65+r(i,6))
  alpha(c,.8-.55*age,()=>disk(c,xx,yy,size,C.gehra))
 }
 if(k>.002){
  pose(c,g,[b.x,b.b],0,0,0,k,k)
  local(c,b.x,b.b,0,()=>{c.scale(k,k);c.translate(-b.x,-b.b);poly(c,P,null,'#ffffffbc',1.8*z)})
 }
})
// 08. Brownian ensemble with reflecting walls. Constant particle count,
// pigment per particle and radius. RMS displacement grows as sqrt(time).
function reflect(x){return 1-abs(1-2*fract(x*.5))}
function mote(i,u,r){
 const v=sqrt(.00015+u),a=r(i,4)*TAU,t=v*sqrt(-2*Math.log(max(.00001,r(i,8))))*.46
 return [cos(a)*t+.009*v*sin(24*u+i),sin(a)*t+.011*v*cos(23*u+i)]
}
register('rang_ka_failna',['beech'],(c,g,u)=>{
 const {P,m,r,z,C,A}=g
 // Work within horizontal chords of a rotated enclosure, not its bounding rectangle.
 // A dropper, when provided by the scene, discharges one compact drop.
 if(g.p.pipette){
  const [x,y]=g.pt(g.p.pipette),f=step(u,0,.115)
  const pos=mid([x,y],m,f*f)
  if(f<1){disk(c,...pos,16*z,C.main,C.gehra,1.6*z);disk(c,pos[0]-5*z,pos[1]-5*z,4*z,'#ffc1ec');return}
  u=(u-.115)/.885
 }
 const origin=A.map(m),sy=sat(origin[1]/A.h+.5),[l,h]=span(A.poly,origin[1])
 const sx=h===l?.5:sat((origin[0]-l)/(h-l))
 inside(c,P,()=>local(c,...A.o,A.a,()=>{
  const rad=max(1.5*z,min(7.4*z,sqrt(A.w*A.h)*.014))
  // One fixed mass per dot. No additional coloured layer.
  for(let j=0;j<3;j++){
   c.beginPath()
   for(let i=j;i<225;i+=3){
    const [dx,dy]=mote(i,u,r),y=(.025+.95*reflect(sy+dy)-.5)*A.h
    const x=within(A.poly,y,.024+.952*reflect(sx+dx))
    c.moveTo(x+rad,y);c.arc(x,y,rad,0,TAU)
   }
   style(c,[C.gehra,C.main,C.main][j])
  }
 }))
})
// 09. Two baths in the coordinates of the membrane. Only small molecules
// traverse pores. Hydrostatic head builds up as the net flow slows.
function osm(u){const d=.156*(1-(1-u)**2);return {left:.26+d,right:.26-d}}
register('osmosis',['disha'],(c,g,u)=>{
 const {b,P,z,r,a}=g,s= a[0]<0?-1:1
 // Gravity fixes the free surface, even if the selected wall is tilted.
 // For thin outlines use a small, level cutaway centred on that wall.
 const inset=b.w<b.h*.6||b.w>b.h*3.1||abs(g.A.a)>.18
 const W=inset?min(g.W*.64,max(345*z,min(b.w,540*z))):b.w,H=inset?W*.61:b.h
 const M={o:[max(W/2,min(g.W-W/2,b.x)),max(H/2,min(g.H-H/2,b.y))],a:0}
 if(inset){
  poly(c,P,'#7de9fd44','#e6fffd',2*z)
  rect(c,M.o[0]-W*.5-8*z,M.o[1]-H*.5-8*z,W+16*z,H+16*z,12*z,'#123344eb','#ccfbff',2*z)
 }
 const e=min(W*.042,H*.034,11*z),head=osm(u)
 local(c,...M.o,M.a,()=>{
  c.scale(s,1);c.translate(-W/2,-H/2)
  const top=x=>(x>0?head.right:head.left)*H
  const slots=Array.from({length:5},(_,i)=>H*(.49+i*.107))
  for(const k of [-1,1]){
   const y=top(k),x=k<0?0:W/2
   rect(c,x,y,W*.5,H-y,0,grad(c,0,y,0,H,k<0?'#a2f3ffc9':'#74d5fdbd','#138ed6d4'))
   line(c,[[x,y],[x+W*.5,y]],'#defdff',3*z)
  }
  const rail=min(.032*W,12*z),gap=1.23*e
  let y=0
  for(const v of [...slots,H+gap]){
   rect(c,W/2-rail,y,rail*2,v-gap-y,rail*.5,'#253c54','#b3dae1',z);y=v+gap
  }
  line(c,[[0,0],[0,H],[W,H],[W,0]],'#f4fbff',3*z)
  for(let i=0;i<29;i++){
   const j=i%5
   const y=slots[j]+sin(i+u*13)*e*.38
   const dir=i%6?1:-1,phase=1-(1-u)**1.5
   const progress=mix(.035+.374*r(i,7),.591+.374*r(i,8),sm(phase,.54*r(i,4),.55+.45*r(i,9)))
   const X=(dir>0?progress:1-progress)*W
   disk(c,X,y,e*.74,'#e1fcff','#107bc9',1.55*z)
  }
  for(let i=0;i<22;i++){
   const side=i%2?1:-1,off=reflect(r(i,22)+.42*u*cos(i))
   const x=W/2+side*(rail+e+(.46*W-rail-e)*off)
   disk(c,x,top(side)+e+(H*.97-top(side)-e)*reflect(r(i,1)+u*.34),e*.56,'#ebffff','#117ccc',z)
  }
  const rad=e*1.94
  for(let i=0;i<13;i++){
   const f=reflect(r(i,9)+u*.73)
   let x=W*.5+rail+rad+(.45*W-rail-rad)*f
   let y=top(1)+rad+(H-top(1)-2*rad)*reflect(r(i,18)+u*.24)
   if(i<3){y=slots[2*i];x=W*.5+rail+rad+.28*W*abs(cos(u*PI*1.6+i*.75))}
   disk(c,x,y,rad,'#ff9e44','#9b4821',max(.7,z*1.4))
   disk(c,x-rad*.28,y-rad*.3,rad*.28,'#ffe2af')
  }
 })
})
// 10–12. Work along the object's principal axis, including diagonal photos.
// Slice sampling only changes the mapping of the original photo.
function tool(c,x,y,angle,length,z,deep=false){
 local(c,x,y,angle,()=>{
  const h=27*z,w=length
  const steel=grad(c,0,-h,0,1,'#647587','#deebed','#91a7b4','#445c70')
  rect(c,-w*.12,-h-40*z,w*.24,42*z,4*z,'#41596a')
  rect(c,-w*.5,-h,w,h,5*z,steel,'#324459',1.4*z)
  rect(c,-w*.49,-6*z,w*.98,6*z,1*z,deep?'#ffad41':'#213f53')
  for(const i of [-1,1]){
   disk(c,i*w*.36,-h*.57,4*z,'#3a5369');disk(c,i*w*.36-z,-h*.61,1.3*z,'#ecfbfd')
  }
 })
}
// Intersect the real polygon with a single strip before drawing. One
// clip per strip avoids repeatedly rasterising a full-size clipping mask.
function trim(P,x,sign){
 const Q=[]
 let a=P[P.length-1]
 for(const b of P){
  const first=sign*(a[0]-x)>=0,second=sign*(b[0]-x)>=0
  if(first!==second)Q.push([x,mix(a[1],b[1],(x-a[0])/(b[0]-a[0]))])
  if(second)Q.push(b)
  a=b
 }
 return Q
}
function slices(c,g,A,N,draw,area=null){
 local(c,...A.o,A.a,()=>{
  if(A.w*A.h>g.W*g.H*.24)c.imageSmoothingEnabled=false
  for(let i=0;i<N;i++){
   const start=area?area[i]:i/N,end=area?area[i+1]:(i+1)/N
   const x=A.w*(start-.5),w=A.w*(end-start)
   if(w<.001)continue
   const poly=trim(trim(A.poly,x-.60,1),x+w+.60,-1)
   if(poly.length<3)continue
   c.save();draw(x+w/2,w,i)
   const Q=poly.map(v=>A.world(...v)),b=box(Q)
   const wall=Q.every(p=>min(abs(p[0]-b.l),abs(p[0]-b.r))<.05)
   // A source rectangle already performs its own crop. Skip a heavy path
   // clip when the entire strip falls between two nearly parallel edges.
   const plain=g.p.img&&wall&&Q.length===4&&[b.l,b.r].every(x=>{
    const ys=Q.filter(q=>abs(q[0]-x)<.05).map(q=>q[1])
    return ys.length===2&&abs(max(...ys)-b.b)<1.05&&abs(min(...ys)-b.t)<1.05
   })
   if(!plain){path(c,poly);c.clip()}
   c.rotate(-A.a);c.translate(-A.o[0],-A.o[1])
   if(g.p.img){
    const q=b,pad=plain?0:2
    const l=max(0,q.l-pad),t=max(0,q.t-pad),w=min(g.W,q.r+pad)-l,h=min(g.H,q.b+pad)-t
    if(w>0&&h>0)c.drawImage(g.p.img,l*g.iw/g.W,t*g.ih/g.H,w*g.iw/g.W,h*g.ih/g.H,l,t,w,h)
   }else original(c,g)
   c.restore()
  }
 })
}
function pushAxis(g){
 const v=sub(g.S,g.m),d=norm(v)<=1?[0,-1]:unit(v),a=Math.atan2(d[1],d[0])-PI/2
 // A flat jaw swivels to meet the nearer pair of parallel faces.
 // A force along a long strip compresses its ends instead of its sides.
 if(g.A.w>1.42*g.A.h){
  const along=abs(dot(d,g.A.ex))
  return along>.79?basis(g.P,g.A.a+PI/2):g.A
 }
 return basis(g.P,a)
}
function pinch(k,q){return {sy:1-.42*k,sx:1+k*(.22+.25*(1-q*q))}}
register('dabna',['srot','deewar'],(c,g,u)=>{
 const {P,z}=g,A=pushAxis(g),h=A.h/2,w=A.w/2,k=sm(u),d=pinch(k,0)
 clearOld(c,g)
 const B=basis(P,A.a+PI/2)
 // Very long oblique jaws otherwise resample the same wide source rectangle on
 // each thin row. For a simple flat band, form the curved silhouette once.
 const angle=abs(sin(2*B.a))
 if(angle>.2&&w>h*2&&P.length===4){
  // Avoid repeating the same large raster crop for an oblique strip. The sides
  // follow the pressure profile and crop the stretched original pixels.
  local(c,...A.o,A.a,()=>{
   const cuts=Array.from({length:53},(_,i)=>{
    const y=(i/26-1)*h*.9999,[left,right]=span(A.poly,y)
    const factor=pinch(k,y/h).sx
    return [left*factor,y*d.sy,right*factor]
   })
   const bounds=cuts.map(([x,y])=>[x,y]).concat(cuts.slice().reverse().map(([,y,x])=>[x,y]))
   c.save();path(c,bounds);c.clip()
   c.scale(d.sx,d.sy);c.rotate(-A.a);c.translate(-A.o[0],-A.o[1])
   original(c,g);c.restore()
  })
 }else slices(c,g,B,36,(y,dy)=>{
  const {sy,sx}=pinch(k,y/h);c.scale(sy,sx)
 })
 local(c,...A.o,A.a,()=>{
  for(const sign of [-1,1]){
   const y=sign*h*.997,spanAtFace=span(A.poly,y),half=min(w*1.17,305*z)
   const contactX=max(-w*.55,min(w*.55,(spanAtFace[0]+spanAtFace[1])*.5))
   const centre=abs(contactX)>half*.9?contactX:0
   tool(c,centre,sign*h*d.sy*.991,sign<0?0:PI,min(w*2.6,610*z),z,true)
  }
 })
})
function stretch(u,extension=.45){const x=1+extension*sm(u);return {x,y:1/sqrt(x)}}
register('khinchna',['deewar'],(c,g,u)=>{
 const {A,z}=g
 // Limit extension when the ends already reach the frame.
 const margin=min(...g.P.map(p=>{
  const dx=A.map(p)[0],v=A.ex.map(q=>q*dx)
  const room=v.map((n,i)=>abs(n)<1e-8?Infinity:max(0,(n>0?[g.W,g.H][i]-p[i]:p[i])-3*z)/abs(n))
  return min(...room)
 }))
 const {x,y}=stretch(u,max(.05,min(.45,margin)))
 clearOld(c,g)
 local(c,...A.o,A.a,()=>{
  c.save();c.scale(x,y)
  path(c,A.poly);c.clip();c.rotate(-A.a);c.translate(-A.o[0],-A.o[1]);original(c,g)
  c.restore()
  if(g.p.look!=='photo')for(const sign of [-1,1])tool(c,A.w*.493*x*sign,0,sign*PI/2,min(A.h*y*1.08,330*z),z,true)
 })
})
function bend(w,h,k){
 const theta=min(.96,w/(h*1.8))*sm(k),R=w/(2*max(.00001,theta)),offset=R*(1-cos(theta))*.5
 return {R,theta,offset,point:(x,y)=>[sin(x/R)*(R-y),R*(1-cos(x/R))+y*cos(x/R)-offset]}
}
register('mudna',['deewar'],(c,g,u)=>{
 const {A,z}=g,a=bend(A.w,A.h,u)
 clearOld(c,g)
 slices(c,g,A,Math.ceil(9+min(1,A.w/(3*A.h))*21),x=>{
  c.translate(...a.point(x,0));c.rotate(x/a.R)
  // Slight overlap on the extended outside of the bend prevents comb gaps.
  c.scale(1+A.h/(2*a.R),1);c.translate(-x,0)
 })
 if(g.p.look==='photo')return
 local(c,...A.o,A.a,()=>{
  for(const sign of [-1,1]){
   const x=sign*A.w*.465;tool(c,...a.point(x,-A.h*.5),x/a.R,min(80*z,A.w*.17),z)
  }
  // Initially identical pairs of marks separate on the outside and
  // approach on the inside. Positions follow the actual two radii.
  {
   const xy=A.poly.map(([x,y])=>[y,x])
   for(let j=1;j<12;j++){
    const x=A.w*(j/12-.5),[lo,hi]=span(xy,x)
    if(hi-lo<12*z)continue
    for(const [v,k] of [[.13,0],[.87,1]]){
     const y=mix(lo,hi,v)
     disk(c,...a.point(x,y),min(6*z,(hi-lo)*.061),k?'#fff8df':'#ffbf63','#314c4f',1.5*z)
    }
   }
  }
  const y=a.point(0,A.h*.5)[1];disk(c,0,y+24*z,24*z,'#496077','#abc3cd',3*z)
  disk(c,0,y+24*z,9*z,'#ebf2f2')
 })
})
// 13. One connected advancing fracture. The two complementary masks
// share the exact jagged seam before the pieces separate.
register('tootna',['srot','deewar'],(c,g,u)=>{
 const {z,D,P,S}=g,A=g.A
 const q=A.map(S),sx=max(-.33,min(.33,q[0]/A.w))*A.w
 const from=q[1]<0?-1:1,y0=span(A.poly.map(([x,y])=>[y,x]),sx)[from<0?0:1]
 const points=rough(g,[sx,y0],[sx*.6,-from*A.h*.61],5,17),trace=points.map(a=>A.world(...a))
 const f=sm(u,.12,.59),v=step(u,.59,1),dy=v*v*min(g.H*.28,max(g.H*.04,g.H*.94-g.b.b))
 const contact=A.world(sx,y0)
 if(v<=0){
  inside(c,P,()=>{
   growLine(c,trace,f,'#fff8d4',5*z);growLine(c,trace,f,'#2d211e',3*z)
   for(const i of [3,6,9,11]){
    const dst=add(points[i],[A.h*.21*(i%2?1:-1),-from*A.h*.19])
    growLine(c,rough(g,points[i],dst,i,5).map(v=>A.world(...v)),step(f,i/17,i/17+.24),'#322728',2*z)
   }
  })
 }else{
  clearOld(c,g)
  for(const k of [-1,1]){
   const Q=[A.world(sx,from*A.h),...trace,A.world(sx*.6,-from*A.h),A.world(k*A.w,-from*A.h),A.world(k*A.w,from*A.h)]
   local(c,...add(add(A.o,A.ex,k*v*.143*A.w),[0,dy]),k*v*.22,()=>{
    c.translate(-A.o[0],-A.o[1]);inside(c,P,()=>inside(c,Q,()=>{original(c,g);line(c,trace,'#fff1c5',4*z)}))
   })
  }
  for(let i=0;i<22;i++){
   const a=trace[1+i%14],dx=(g.r(i,5)-.5)*v*D*.68,y=a[1]+v*v*D*.47-g.r(i,3)*v*D*.15
   const l=z*(2+6*g.r(i,8))*(1-.8*v)
   poly(c,[[a[0]+dx,y],[a[0]+dx+l,y+l],[a[0]+dx-l,y+l*1.27]],i%2?g.C.main:g.C.gehra)
  }
 }
 const rise=1-sm(u,0,.15)+sm(u,.23,.62)
 local(c,...A.world(sx,y0+from*rise*72*z),A.a+(from>0?PI:0),()=>{
  rect(c,-8*z,-93*z,16*z,74*z,3*z,'#b57548')
  poly(c,[[-38*z,-37*z],[38*z,-37*z],[38*z,-20*z],[0,0],[-38*z,-20*z]].map(q=>q),'#394957','#879ea8',2*z)
 })
 if(u>.09&&u<.23)halo(c,...contact,38*z,'#fffcd6e1','#ffce7200')
})
// 14. Ballistic arcs at constant g and a fixed speed restitution.
function flight(u){
 const e=.59,N=5,T=1+2*e*(1-e**N)/(1-e)
 let t=u*T
 if(t<=1)return {up:1-t*t,hit:sm(t,.936,1),i:0}
 t-=1
 for(let i=1;i<=N;i++){
  const v=e**i
  if(t<2*v)return {up:t*(2*v-t),hit:max(0,1-min(t,2*v-t)/.059)*v,i}
  t-=2*v
 }
 return {up:0,hit:0,i:N}
}
register('gir_kar_uchhalna',['tak','deewar'],(c,g,u)=>{
 const {b,T,z,H}=g,f=flight(u),y=T[1]>b.b?T[1]:H*.97,x=T[0],distance=max(0,y-b.b)
 // Keep a long object from hiding its own rebound by excessive deformation.
 const deform=min(.16,distance*.16/b.h)
 const yy=y-distance*f.up,xx=mix(b.x,x,u),k=1-deform*f.hit
 clearOld(c,g)
 if(g.p.look!=='photo')line(c,[[x-b.w*.8,y+2*z],[x+b.w*.8,y+2*z]],'#36597599',3*z)
 oval(c,xx,y+3*z,b.w*(.5-f.up*.28),8*z,'#1d365e47')
 pose(c,g,[b.x,b.b],xx-b.x,yy-b.b,0,1/sqrt(k),k)
 // A small zoom on the actual lowest contact resolves successive low
 // rebounds without raising the object or moving the ground.
 if(g.p.look!=='photo'&&distance>0&&distance<H*.16&&b.w<g.W*.38){
  const fac=min(5,H*.255/distance),r=H*.17
  const bottom=g.P.reduce((p,q)=>p[1]>q[1]?p:q)
  const contactX=xx+(bottom[0]-b.x)/sqrt(k)
  const X=contactX<g.W/2?g.W-r-26*z:r+26*z,Y=H*.64
  if(abs(X-contactX)>r*1.3){
   line(c,[[contactX,yy],[X,Y]],'#b7d6e8c9',2*z)
   disk(c,X,Y,r,'#142f41','#b8deef',4*z)
   c.save();c.beginPath();c.arc(X,Y,r-2*z,0,TAU);c.clip()
   c.translate(X,Y+r*.63);c.scale(fac,fac);c.translate(-contactX,-y)
   line(c,[[contactX-r,y+1*z],[contactX+r,y+1*z]],'#a9d1de',1.9*z)
   oval(c,contactX,y,16*z*(1-.45*f.up),1.65*z,'#8fddf9aa')
   pose(c,g,[b.x,b.b],xx-b.x,yy-b.b,0,1/sqrt(k),k)
   c.restore()
  }
 }
})
// 15. A translating disturbance, not translating material.
function pulse(x,u){const d=x-(1.55*u-.18);return Math.exp(-d*d*39)*cos(16*d)}
register('lehar',['deewar','srot'],(c,g,u)=>{
 const {A,S,z,H}=g,dir=A.map(S)[0]>0?-1:1,h=min(H*.122,A.w*.105)
 const displacement=x=>-h*pulse(.5+dir*x/A.w,u)*sm(u,0,.065)
 clearOld(c,g)
 const middle=dir>0?1.55*u-.18:1.18-1.55*u
 const nodes=[0]
 for(let j=-13;j<=13;j++){const f=middle+j/39;if(f>0&&f<1)nodes.push(f)}
 nodes.push(1)
 slices(c,g,A,nodes.length-1,(x,w)=>{
  // Outside the pulse the material is at rest. Use a single photographic
  // patch there. Interpolate exactly from edge to edge inside the pulse.
  const a=displacement(x-w*.5),b=displacement(x+w*.5)
  c.translate(x,(a+b)*.5);c.transform(1,(b-a)/w,0,1,0,0);c.translate(-x,0)
 },nodes)
 if(g.p.look==='photo')return
 local(c,...A.o,A.a,()=>{
  for(let i=0;i<8;i++){
   const x=(i/7-.5)*A.w*.91,y=displacement(x)
   disk(c,x,y,7*z,i===3?'#ff8d47':'#f7f1c4','#345767',2*z)
  }
  const X=-A.w*.49*dir,Y=displacement(X)
  // Fixed guide makes the launch point visible as the clamp oscillates.
  rect(c,X-7*z,-h-18*z,14*z,2*h+36*z,6*z,'#566f7e','#d3dfe2',1.7*z)
  rect(c,X-17*z,Y-min(48*z,A.h*.45),34*z,min(96*z,A.h*.9),8*z,'#374963','#e9ede4',2*z)
  disk(c,X,Y,7*z,'#ffa354')
 })
})
// 16. Intersect the ray with real edges. The exit is parallel to entry
// only for parallel faces. At a steep exit the ray can reflect internally.
const cross=(a,b)=>a[0]*b[1]-a[1]*b[0]
function hit(P,o,d){
 let best=null
 for(let i=0;i<P.length;i++){
  const a=P[i],v=sub(P[(i+1)%P.length],a),z=cross(d,v)
  if(abs(z)<1e-8)continue
  const t=cross(sub(a,o),v)/z,k=cross(sub(a,o),d)/z
  if(t>.001&&k>=-1e-8&&k<=1+1e-8&&(!best||t<best.t)){
   let n=unit([-v[1],v[0]]);if(dot(d,n)>0)n=[-n[0],-n[1]]
   best={point:add(o,d,t),t,n}
  }
 }
 return best
}
function refract(d,n,eta){
 const x=-dot(n,d),k=1-eta*eta*(1-x*x)
 if(k<0)return {tir:true,v:add(d,n,2*x)}
 return {tir:false,v:add([eta*d[0],eta*d[1]],n,eta*x-sqrt(k))}
}
function rays(g,bend){
 const {S,m,P,W,H}=g,N=max(1.001,g.p.n||1.52)
 let d=unit(sub(m,S)),o=S,inside=contains(P,...S),out=[]
 if(norm(sub(S,m))<=1){o=add(m,[-1,-.25],W*.4);d=unit(sub(m,o));inside=contains(P,...o)}
 const bounds=[[0,0],[W,0],[W,H],[0,H]]
 for(let i=0;i<6;i++){
  const b=hit(bounds,o,d),h=hit(P,o,d)
  if(!h||b&&b.t<h.t-.01){if(b)out.push({a:o,b:b.point,d,t:b.t,inside});break}
  out.push({a:o,b:h.point,d,t:h.t,n:h.n,inside})
  if(!bend&&inside)break
  const k=refract(d,h.n,inside?N:1/N)
  if(!k.tir)inside=!inside
  o=h.point;d=k.v
 }
 return out
}
function lamp(c,S,d,z){
 local(c,...S,Math.atan2(d[1],d[0]),()=>{
  rect(c,-75*z,-20*z,73*z,40*z,9*z,grad(c,0,-20*z,0,20*z,'#496074','#8a9aa8','#16283e'),'#0c2237',2*z)
  for(let i=0;i<4;i++)rect(c,(-66+i*8)*z,-17*z,4*z,34*z,z,'#293c51')
  rect(c,-17*z,-24*z,17*z,48*z,3*z,'#e38239')
  oval(c,0,0,5*z,21*z,'#fff7b2')
 })
}
function optics(c,g,u,transmit){
 const {P,z}=g,segments=rays(g,transmit)
 if(!segments.length)return
 const total=segments.reduce((a,s)=>a+s.t,0)
 const a=segments[0]
 if(g.p.look!=='photo'){lamp(c,a.a,a.d,z);halo(c,...a.a,57*z,'#fff071ab','#ffc21d00')}
 if(transmit)poly(c,P,'#56e9ff2a','#a4f7ffcb',3*z)
 let consumed=0
 for(const s of segments){
  const v=sat((u/.81*total-consumed)/s.t)
  if(v<=0)break
  const end=mid(s.a,s.b,v),absorb=!transmit&&s.inside
  if(absorb)inside(c,P,()=>{
   const k=sm(v,0,.75)
   for(let i=0;i<6;i++){
    const x=i/6,h=mid(s.a,s.b,x)
    if(x>=v)break
    alpha(c,k*sm(v,x,x+.1)*Math.exp(-3*x),()=>halo(c,...h,min(138*z,.92*g.D),'#ff5e12e8','#ff6f0a00'))
   }
  })
  const L=(color,width)=>{
   let paint=color
   if(absorb){
    paint=c.createLinearGradient(...s.a,...s.b)
    for(let j=0;j<=10;j++)paint.addColorStop(j*.1,color+Math.round(255*Math.exp(-.43*j)).toString(16).padStart(2,'0'))
   }
   line(c,[s.a,end],paint,width*z)
  }
  alpha(c,.16,()=>L('#ffb009',32));alpha(c,.46,()=>L('#ffac18',13));L('#ffeb66',6);L('#fffceb',2.4)
  if(v===1&&s.n&&!absorb){
   if(transmit){
    c.setLineDash([6*z,8*z]);line(c,[add(end,s.n,55*z),add(end,s.n,-55*z)],'#d8f8ffbf',1.7*z);c.setLineDash([])
   }
   halo(c,...end,22*z,'#fff8aafc','#fff7a500')
  }
  if(!absorb)disk(c,...end,4*z,'#ffffff')
  consumed+=s.t
 }
}
register('roshni_ka_mudna',['srot','beech'],(c,g,u)=>optics(c,g,u,true))
register('roshni_sokhna',['srot','beech'],(c,g,u)=>optics(c,g,u,false))
// 18. Increasing magnetic attraction, with contact clamped at the pole face.
function attraction(u){const q=step(u,.06,.94);return .07*q+.93*q**3.4}
register('chumbak_kheenchna',['srot','deewar'],(c,g,u)=>{
 const {S,m,P,z}=g,d=unit(sub(m,S)),theta=Math.atan2(d[1],d[0])
 // Respect the nearest surface along the pole, not just the centre.
 const a=min(...P.map(v=>dot(sub(v,S),d))),k=attraction(u),delta=max(0,a-2*z)*k
 clearOld(c,g)
 local(c,...S,theta,()=>{
  const R=min(102*z,max(g.D*.99,55*z),max(z*20,min(g.W-S[0],g.H-S[1],S[0],S[1])*.52))
  for(let j=0;j<5;j++){
   const l=R*(1.1+.48*j),w=R*(.53+.061*j)
   c.beginPath();c.moveTo(0,-w);c.bezierCurveTo(l,-w*1.38,l,w*1.38,0,w);style(c,null,'#2c7ca57e',1.8*z)
  }
  for(const sign of [1,-1]){
   c.beginPath();c.moveTo(0,sign*R*.67);c.lineTo(-R*.91,sign*R*.67)
   c.arc(-R*.91,0,R*.67,sign*PI/2,sign*PI,sign===-1)
   c.lineCap='butt';style(c,null,sign>0?'#215fbc':'#d93f38',R*.61)
   rect(c,-R*.23,R*(sign*.67-.305),R*.23,R*.61,1.5*z,grad(c,0,-R,0,R,'#e1f0f1','#546377','#c8dae2'))
   line(c,[[-R*.84,sign*R*.70],[-R*.31,sign*R*.70]],'#ffffff6e',4*z)
  }
 })
 pose(c,g,m,-d[0]*delta,-d[1]*delta,0,1,1)
 // A small circular view shows the actual shrinking gap, anchored to
 // the same magnet. No change to the pole or the motion in the photo.
 if(a>5*z&&a<g.W*.125&&g.D>g.H*.2){
  const right=S[0]<g.W/2,low=S[1]<g.H/2
  const X=right?g.W*.844:g.W*.156,Y=low?g.H*.76:g.H*.24,R=105*z
  const factor=min(5,1.15*R/a)
  const crossing=hit(P,S,d)
  const contact=S,origin=add(S,d,(crossing?.t||a)*.5)
  if(factor>1&&norm(sub([X,Y],origin))>R*1.35){
   line(c,[origin,[X,Y]],'#e0f9ffe0',1.8*z)
   disk(c,X,Y,R,'#123941','#ccfbff',3*z)
   c.save();c.beginPath();c.arc(X,Y,R-2*z,0,TAU);c.clip()
   c.translate(X,Y);c.scale(factor,factor);c.translate(-origin[0],-origin[1])
   local(c,...contact,theta,()=>{
    const w=R/factor
    for(const sign of [-1,1]){
     rect(c,-w,sign*w*.34-w*.145,w,w*.29,z,sign===1?'#337dea':'#e54241')
     rect(c,-w*.105,sign*w*.34-w*.145,w*.105,w*.29,z,'#c0e0ea')
    }
   })
   pose(c,g,m,-d[0]*delta,-d[1]*delta,0,1,1)
   c.restore()
  }
 }
 if(k>.94)halo(c,...S,45*z,'#d4f5ffb8','#8ddafc00')
})
// 19. Keep old tissue fixed. Add a small new elongation zone behind the
// original moving cap. Old landmarks do not move or drift apart.
function tipOffset(x,w,added){return x>w*.36?added:0}
register('ugna',['disha','deewar'],(c,g,u)=>{
 const {z,A,m,P,p}=g,d=unit(p.disha||[0,-1]),axisDir=dot(d,A.ex)
 const a=abs(axisDir)<.38?Math.atan2(d[1],d[0]):A.a+(axisDir<0?PI:0)
 const L=basis(P,a),len=L.w,cap=.36*len
 const limit=min(...P.filter(v=>L.map(v)[0]>=cap).map(([x,y])=>min(
   abs(L.ex[0])<1e-6?Infinity:(L.ex[0]>0?g.W-x:x)/abs(L.ex[0]),
   abs(L.ex[1])<1e-6?Infinity:(L.ex[1]>0?g.H-y:y)/abs(L.ex[1]))))
 const added=min((p.vridhi??.52)*len,max(0,limit-2*z))*sm(u)
 const col=L.poly.map(([x,y])=>[y,x]),[lo,hi]=span(col,cap)
 const ext=max(3*z,(hi-lo)*.5)
 if(L.h>len*.76){
  // When the selection is broad, extend only a narrow, tip-shaped region.
  // Old tissue, including both shoulders, is drawn by the caller unchanged.
  const [front,tail]=span(L.poly,0),start=tail-len*.026
  const tip=min(len*.095,L.h*.087),root=max(-len*.45,start-len*.23)
  const shaft=added+len*.015
  if(shaft>1*z&&tail>front){
   local(c,...L.o,L.a,()=>{
    c.save()
    c.beginPath();c.moveTo(start,-tip)
    c.lineTo(start+shaft*.80,-tip*.74)
    c.quadraticCurveTo(start+shaft*1.21,0,start+shaft*.80,tip*.74)
    c.lineTo(start,tip);c.closePath();c.clip()
    c.save();c.translate(start,0);c.scale(shaft/(start-root),1);c.translate(-root,0)
    c.rotate(-L.a);c.translate(-L.o[0],-L.o[1]);original(c,g);c.restore()
    rect(c,start,-tip,shaft,2*tip,0,grad(c,start,0,start+shaft,0,'#86d6344f','#acfa638c'))
    for(let j=0;j*17*z<shaft-4*z;j++)line(c,[[start+j*17*z,-tip],[start+j*17*z,tip]],'#3865328a',1.4*z)
    c.restore()
    for(const q of [-.26,-.07,.13])line(c,[[len*q,-tip*.7],[len*q,tip*.7]],'#f5ffbd',max(z*2,tip*.11))
    halo(c,start+shaft*.90,0,tip*.91,'#effdb9b0','#d1ff8500')
   })
  }
  if(p.srot)sun(c,g,u)
  return
 }
 clearOld(c,g)
 local(c,...L.o,L.a,()=>{
  function part(x,w,shift){
   c.save();c.translate(shift,0);c.beginPath();c.rect(x,-L.h,w,L.h*2);c.clip();path(c,L.poly);c.clip()
   c.rotate(-L.a);c.translate(-L.o[0],-L.o[1]);original(c,g);c.restore()
  }
  part(-len/2-2,len/2+cap+2.5,0)
  const d0=max(.65*ext,2*z)
  if(added>0){
   c.save();c.beginPath();c.rect(cap-.45,lo,added+1,hi-lo);c.clip()
   c.translate(cap,0);c.scale((added+1)/d0,1);c.translate(-cap+d0,0)
   c.rotate(-L.a);c.translate(-L.o[0],-L.o[1]);original(c,g);c.restore()
   rect(c,cap,lo,added,hi-lo,0,grad(c,cap,0,cap+added,0,'#b7ea7300','#b5ec5355'))
   for(let j=0;j<14;j++){
    const x=cap+j*21*z;if(x>cap+added-5*z)break
    line(c,[[x,lo+1],[x,hi-1]],'#3f6d4085',1.45*z)
   }
  }
  part(cap-.5,len,tipOffset(cap+.1,len,added))
  halo(c,len*.46+added,0,min(79*z,3*ext),'#eaff9982','#b5ff6400')
  for(const q of [-.26,-.07,.13]){
   const [a,b]=span(col,len*q)
   line(c,[[len*q,a+(b-a)*.25],[len*q,b-(b-a)*.25]],'#f5ffbd',max(z*1.4,ext*.08))
  }
 })
 if(p.srot)sun(c,g,u)
})
// 20. Follow the fast stream along the selected bank. Remove soil where
// velocity is greatest. Grain trajectories start at that moving boundary.
function retreat(t,u){return u*(.045+.54*Math.exp(-((t-.46)**2)/.054))}
// The current advances fastest through the eroding apex. Speed stays
// positive and reaches its peak at the same point as maximum retreat.
function stream(q){
 const v=fract(q),k=.62/TAU
 return v-k*(sin(TAU*(v+.024))-sin(TAU*.024))
}
register('nadi_ka_kataav',['srot','disha'],(c,g,u)=>{
 const {A,P,S,z,r,C}=g,side=A.map(S)[1]>0?1:-1,d=dot(g.a,A.ex)<0?-1:1
 const w=A.w,h=A.h,cols=A.poly.map(([x,y])=>[y,x])
 function edge(t,k){
  const x=(t-.5)*w*.9999,[a,b]=span(cols,x),y=side<0?a:b
  return [x,y-side*(b-a)*retreat(t,k)]
 }
 local(c,...A.o,A.a,()=>{
  const shore=Array.from({length:43},(_,i)=>edge(i/42,u))
  const wet=[[-w*.5-2,side*(h*.5+4)],...shore,[w*.5+2,side*(h*.5+4)]]
  if(g.p.saaf)inside(c,wet,()=>{c.rotate(-A.a);c.translate(-A.o[0],-A.o[1]);c.drawImage(g.p.saaf,0,0,g.W,g.H)})
  else inside(c,A.poly,()=>poly(c,wet,grad(c,0,-h*.4,0,h*.5,'#488e9d','#227883','#73b1b9')))
  const belt=min(115*z,max(68*z,h*.38))
  const outer=shore.map(([x,y])=>[x,y+side*belt])
  const water=shore.concat(outer.slice().reverse())
  // Where the input is a bare bank, supply the neighbouring channel.
  poly(c,water,g.p.nahar?'#1b85982b':'#1e7989e9')
  line(c,shore,'#6f432e',max(2*z,h*.036));line(c,shore,'#ebc58f',2*z)
  for(let j=0;j<5;j++){
   const yd=side*(8*z+j*6*z)
   const from=.27+j*.014,to=.68-j*.011
   const streak=Array.from({length:20},(_,i)=>{const [x,y]=edge(mix(from,to,i/19),u);return [x,y+yd]})
   line(c,streak,'#7ae5ef33',6*z)
  }
  for(let i=0;i<62;i++){
   const lane=i%3,close=lane!==0
   const phase=r(i,2)+u*(close?.55+.34*r(i,4):.16+.05*r(i,4))*d
   const t=close?stream(phase):fract(phase),a=side*belt*(close?.09+.42*r(i,8):.61+.31*r(i,8))
   const len=close?.01+.045*(.5-.5*cos(TAU*(phase+.024))):.009
   const streak=Array.from({length:4},(_,j)=>{const [x,y]=edge(sat(t-d*len*(1-j/3)),u);return [x,y+a]})
   line(c,streak,close?'#daffffdb':'#7ad9e4ad',z*(close?2.7:1.5))
  }
  for(let i=0;i<69;i++){
   const birth=r(i,8)*.94,age=u-birth;if(age<=0)continue
   const tx=.32+.30*r(i,1),progress=tx+d*age*(.62+r(i,5)*.32)
   if(progress<.01||progress>.99)continue
   const t=stream(progress)
   const [x,y]=edge(t,u),dist=side*(1-Math.exp(-age*7))*(.17+.63*r(i,9))*min(100*z,h*.76)
   const rad=(3+7*r(i,4))*z*(1-.49*age)
   oval(c,x,y+dist,rad,rad*.76,i%3?C.main:C.gehra,'#765336',.5*z)
  }
 })
})
// Select one explicit, affirmative event. The caller provides the lexicon.
// Exemplars and negative test lines are intentionally not read here.
function pehchano(line,shabd){
 const normal=s=>' '+String(s).normalize('NFKC').toLowerCase()
  .replace(/[’']/gu,'').replace(/[^\p{L}\p{M}\p{N}]+/gu,' ').trim()+' '
 const clean=normal(line)
 if(!shabd||/[?？]/u.test(line)||/\b(?:nahi+n?|nahin|nhi|mat|bina|na|not|never|without|no|dont|wont|doesnt|didnt|isnt|arent|cannot|cant|neither|nor|unable|would|might|if|unless|maybe|agar|shayad|kaash|avoid|prevent|stops?|stopped|meaning|means|definition|spell|word|shabd|matlab)\b| (?:नहीं|नही|मत|बिना|अगर|शायद|न|शब्द|मतलब) /u.test(clean))return null
 const has=t=>clean.includes(normal(t))
 const results=[]
 for(const [key,v] of Object.entries(shabd)){
  if(!KRIYA[key]||!Array.isArray(v.roop))continue
  const matches=[...v.roop,...v.anya||[]].filter(has)
  if(!matches.length||(v.rok||[]).some(has))continue
  const phrase=matches.some(t=>normal(t)===clean)
  if(!phrase&&v.sandarbh?.length&&!v.sandarbh.some(has))continue
  results.push(key)
 }
 return results.length===1?results[0]:null
}
root.pehchanoKriya=pehchano
const jaanch={touch45,flow45,meltShape,rise,dew,osm,mote,reflect,pinch,stretch,bend,flight,pulse,refract,rays,attraction,stream,retreat,tipOffset,axis,scene,prepare,kitna}
if(typeof module!=='undefined')module.exports={KRIYA,kitna,beej,jaanch,pehchano}
})(globalThis)
