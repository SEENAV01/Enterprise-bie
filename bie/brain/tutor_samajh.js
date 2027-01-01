// Text may nominate an action. Only compiled rows have any results.
(function(root){
'use strict';
const NA='iska jaancha hua jawab abhi nahi hai';
const words=t=>String(t||'').normalize('NFKC').toLowerCase().replace(/(\d)(m\/s|seconds?|mins?)\b/g,'$1 $2')
  .match(/[a-z]+[\da-z]*|\d+[a-z]+|[+-]?\d+(?:\.\d+)?|[\p{L}\p{M}]+/gu)||[];
const norm=t=>words(t).join(' ');
const contains=(s,v)=>(' '+s+' ').includes(' '+norm(v)+' ');
const misc=new Set(words('a an the is to in on at from by of into are it this that does did do he its his their my and or when what why which how many much where get gets gives give go goes come comes happens would will could can you me show i if instead then without want see tell explain please no not with be any still all would there during for same even after before was who long time total off turn switch switched  block remove removed stop stops down compare difference between vs different count number zero up take takes out send sends work works slow slower slowly motion speed top height maximum max ground hits hit lands land throw throw it thrown toss roof building peak high far seconds second s m velocity initial acceleration launch reaches highest rise rises upward fall back return starts close closed open half rotate spin inside behind turn around atom atoms from through show direction path route move moving next pass passes where does happen why so or source destination first more less higher lower takes longer'
+' kya hai h he hain ye yeh is ise isko isse yehi usko woh wo vo voh us iska uska iski uski inka ka ke ki ko k kis kisko kise kisse kab kaun kon konsa se mein me mai p pe pr par aur or to toh fir phir nahi nai ni nhi nhin nahin na ho hota hoti hoon hoo hoga hogi hote hua hoti tha bhi hi ab agar agr yadi bina de dein den do du doon hata hta hatao hataye hataane hatane hataya hatayen rok roko ruke ruk rukta rukega rukenge band bnd bandh kar kr karo karu karen krde krdo kardo karde karne laga dena hota kya sab ek saath sath pehle koi chalta rahega chalega chalti rukegi kaise kese kaha kahan kahaan kidhar kidhr kdr se tak deta deti dena le leta leti lata aata aati aaya ata jata jaata jati jaati jayegi jaygi jayega jaega jaegi jata jaye leke aage baad piche peeche apna apni vapas wapas kabhi aayegi aaega aayega aati kyun kyu kyon q btao batao samjhao dikha dikhao zara sir plz pls kitni kitne kitna ktni ktna ktne kitana farak fark antar farq alag dono donon upar upr niche neeche uncha unchi ooncha der samay waqt kitni tezi fenku pheku phenku phenkun feku phenka fenka phenke fek feka feko phenko uchla utha jayegi chhat chat chath chhat se slo mo dheere dhire ghumao ghuma ghumake andar khula khol kholdu aadha adha aadhi v kuch sahi galat do teen char paanch kaha milega jayega kahan milega jaygi count'));
function intent(t){
 if(/\b(kyu[n]?|kyon|why|q|kyo)\b/.test(t))return /\b(na|nhi|ni|nahi|not|no|nahin)\b/.test(t)?'kyun_nahi':'kyun';
 if(/\b(kt?n[aei]|kitn[aei]|kitan[aei]|number|how (many|much|high|long)|count)\b/.test(t))return 'number';
 return 'kya';
}
// Roman spelling, Hindi endings and Devanagari input use the same small set of roots.
// Short model ids and chemical formulae never go through edit-distance matching.
const dev='अआइईउऊएऐओऔकखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह';
const letters=Object.fromEntries([...dev].map((c,i)=>[c,
 'a aa i ee u oo e ai o au k kh g gh n ch chh j jh n t th d dh n t th d dh n p ph b bh m y r l v sh sh s h'.split(' ')[i]]));
const marks={'ा':'a','ि':'i','ी':'i','ु':'u','ू':'u','े':'e','ै':'ai','ो':'o','ौ':'au','्':'','ृ':'ri'};
function roman(s){
 return s.replace(/[\u0900-\u097f]+/gu,z=>{
  let w='';
  for(let i=0;i<z.length;i++){
   const c=z[i],n=z[i+1];
   if(c>='०'&&c<='९')w+=String(c.charCodeAt(0)-2406);
   else if(c==='ं'||c==='ँ')w+='n';
   else if(c in letters){
    w+=letters[c];
    if(c>='क')w+=n in marks?marks[z[++i]]:!n||n==='़'||n==='ं'?'':'a';
   }
  }
  return w||z;
 });
}
const simple=w=>w.replace(/aa+/g,'a').replace(/ee+/g,'i').replace(/oo+/g,'u').replace(/([a-z])\1+/g,'$1');
const sound=w=>simple(w).replace(/bh|ph|th|dh|kh|gh|chh/g,a=>a.slice(0,-1)).replace(/v/g,'w').replace(/[aeiou]/g,'');
const suffix=/(?:ing|ed|waale|wali|wale|ane|na|ne|te|ega|egi|enge|engi|ta|ti|kar|ke|tae|ye|en|ien|ayen|e|a|i|o|s)$/;
const rootOf=w=>{let v=simple(w);return v.length>=4?v.replace(suffix,''):v};
const closeToken=(a,b)=>{
 if(a===b)return 5;
 if(Math.min(a.length,b.length)<4||/\d/.test(a+b))return 0;
 if(simple(a)===simple(b))return 4;
 if(Math.min(a.length,b.length)>=5&&sound(a).length>=3&&sound(a)===sound(b))return 3;
 if(Math.min(a.length,b.length)<6||Math.abs(a.length-b.length)>1)return 0;
 let i=0,j=0;
 while(i<a.length&&i<b.length&&a[i]===b[i])i++;
 while(j<Math.min(a.length,b.length)-i&&a.at(-1-j)===b.at(-1-j))j++;
 return i+j>=Math.max(a.length,b.length)-1?2:0;
};
function match(text,items){
 const tokens=words(text),hits=[],used=new Set();
 for(let i=0;i<tokens.length;i++){
  let longest=0,best=0,group=[];
  for(const x of items)for(const a of x.aliases){
   const q=words(a);
   if(!q.length||q.length<longest||i+q.length>tokens.length)continue;
   const grade=Math.min(...q.map((w,j)=>closeToken(tokens[i+j],w)));
   if(!grade||q.length===longest&&grade<best)continue;
   if(q.length>longest||grade>best){group=[];longest=q.length;best=grade;}
   if(!group.includes(x))group.push(x);
  }
  if(group.length){
   // Exact short name wins over the last word of a longer name.
   const own=group.filter(x=>[x.kis,x.label].some(n=>norm(n)===tokens.slice(i,i+longest).join(' ')));
   hits.push({i,group:own.length?own:group,grade:best});
   for(let j=0;j<longest;j++)used.add(i+j);
   i+=longest-1;
  }
 }
 return {tokens,hits,used};
}
const stop=new Set(words('ab aap kuch koi bilkul phir fir tab abhi to aur kyu kyun kyunki kya kaisa kaise kaun hain hoga agar jara zara please bhai sir pe par kare kya hoga agar aisa waisa idhar udhar sa ho jayega jayegi mujhe mujhe inki inke kaise batao btao kyon kyu kyonki matlab both about from also in a the which do happen'));
const content=s=>words(s).filter(w=>w.length>2&&!stop.has(w)&&!misc.has(w));
const related=(a,b)=>closeToken(a,b)>0||Math.min(a.length,b.length)>=5&&[a,b].some(w=>w.endsWith('ing'))&&a.replace(/ing$/,'')===b.replace(/ing$/,'')||(rootOf(a).length>=3&&rootOf(a)===rootOf(b))||
  (a.length>=4&&b.length>=4&&sound(rootOf(a)).length>=2&&sound(rootOf(a))===sound(rootOf(b)));
function evidence(t,k,pack,recognised,chosen,near){
 const why=/\b(kyu[n]?|kyon|kyo|why|q|wajah|vajah|karan|reason|kaaran|kahe)\b/.test(t);
 const query=content(t),rows=[];
 const covered=recognised.flatMap(x=>x.aliases.flatMap(words));
 const contrast=/\b(farak|farq|difference|compare|different|alag|fark|vs)\b/.test(t);
 for(const r of pack.rows){
  const d=r.nateeja;
  if(!d.op)continue;
  const x=pack.things.find(a=>a.id===d.id);
  const exact=norm(d.q)===t||norm(d.en)===t;
  const named=recognised.includes(x),touch=chosen===x,local=near.includes(x);
  const direct=d.op==='kyun';
  if(!exact&&direct&&!why)continue;
  if(!named&&!touch&&!local&&!exact)continue;
  if(!exact&&!direct&&why&&!d.kism.startsWith('kyun'))continue;
  if(!exact&&contrast&&d.kism!=='farak')continue;
  const keys=content([d.q,d.en,direct?d.answer:''].join(' '));
  const matched=[...new Set(query.filter(w=>keys.some(y=>related(w,y))))];
  const clues=matched.filter(w=>!covered.includes(w)&&!x.aliases.some(a=>words(a).includes(w)));
  let rank=(d.n===k.n?1.4:Math.abs(d.n-k.n)<=2?.6:0)+(named?1.7:0)+(touch?1.6:0);
  if(why&&d.kism.startsWith('kyun'))rank+=1.7;
  if(why&&!direct&&Math.abs(d.n-k.n)>3&&!touch&&(matched.length<2||chosen&&chosen!==x))continue;
  if(contrast&&d.kism==='farak')rank+=3;
  if(d.kism==='kahan_se'&&/\b(from|where|kahan se|kidhar|kaunsi|se|bante)\b/.test(t))rank+=1;
  if(d.kism==='kahan_gaya'&&/\b(where|kidhar|bana|aage|age|kahan|kaha)\b/.test(t))rank+=1;
  if(direct&&d.frame.world===pack.where[k.n])rank+=.6;
  // When several nouns occur in one causal question, the local action outranks
  // a remote explanation which happens to mention one of the same ingredients.
  if(direct&&why&&recognised.length>1){
    if(d.n===k.n&&named&&(touch||recognised.at(-1)===x))rank+=2;
    if(Math.abs(d.n-k.n)>3&&!touch&&recognised.some(y=>near.includes(y)||y===chosen))rank-=3;
  }
  
  if(!exact&&!why&&!contrast&&d.kism.startsWith('kyun')&&!/\b(how|kaise|kese|kaaran|wajah|reason)\b/.test(t))continue;
  if(!direct&&d.kism.startsWith('kyun')&&!why&&!exact)rank-=1.4;
  if(contrast&&!direct&&named&&recognised.length>1)rank+=1;
  const aliases=x.aliases.flatMap(words);
  const keyHits=matched.filter(w=>!aliases.includes(w)).length;
  rank+=Math.min(4,clues.length*1.7)+Math.min(2.5,keyHits*.9);
  if(direct&&why&&named&&recognised[0]===x)rank+=.8;
  if(why&&!exact&&recognised.length>1){const said=norm([d.q,d.en,d.answer].join(' '));if(recognised.some(y=>!y.aliases.some(a=>contains(said,a))))rank-=3;}
  // A question may describe a relation without literally repeating its words.
  // Only trust that shortcut with an object plus direction and a local source.
  const direction=d.kism==='kahan_gaya'&&/\b(jaati|jati|jaata|jata|gaya|aage|kidhar|kahan|where.*go|goes|destination)\b/.test(t)||
    d.kism==='kahan_se'&&/\b(from|source|kahan se|kidhar|aate|bant[ei]|utpatti|srot)\b/.test(t);
  const nearSource=(d.n===k.n||touch&&Math.abs(d.n-k.n)<=1);
  const anchors=recognised.filter(y=>y.aliases.some(a=>contains(norm(d.q+' '+d.en),a)));
  const linked=nearSource&&(named&&d.kism==='kya'&&recognised.length>1&&anchors.length>=2||direction&&(named||touch)||anchors.length>=2&&(named||touch)&&d.kism==='kyun_nahi'&&why);
  if(linked)rank+=2.4;
  if(direct&&why&&touch&&d.n===k.n)rank+=2;
  if(!direct&&nearSource&&why&&d.kism.startsWith('kyun')&&clues.length)rank+=1.2;
  if(!direct&&clues.length>=2)rank+=1;
  if(!exact&&!linked&&!clues.length&&!(direct&&why&&(touch||named)&&Math.abs(d.n-k.n)<=1&&(query.length<=2||named&&touch&&recognised.length>1)&&(!recognised.length||named))&&!(contrast&&named&&recognised.length>1))continue;
  if(exact||rank>=4.45&&(keyHits||direct||contrast||linked))rows.push({r,x,rank:exact?100:rank});
 }
 return rows.sort((a,b)=>b.rank-a.rank);
}
// Separate a negative condition from the absence of the object and from a negative question.
function scope(t){
 const roots=t.split(' ').map(w=>{
  const u=w==='off'?w:simple(w);
  if(/^(bandh?|bndh?|close[ds]?|shut|blocked|shutdown|off|inactive|disabled|ruk\w*|rok\w*|hata\w*|hat|hta\w*|remove\w*|stop\w*|block|halt)$/.test(u))return 'cut';
  if(/^(not|never|mat|mt|nahi|nhi|ni|na|nai|nahin|n)$/.test(u))return 'neg';
  if(/^(open|on|chalu|khol\w*|khul\w*)$/.test(u))return 'open';
  return u;
 });
 const i=roots.indexOf('cut'),o=roots.indexOf('open');
 const neg=at=>at>=0&&(roots[at+1]==='neg'||roots[at-1]==='neg'||(roots[at-2]==='neg'&&/^(switch|turn|kar|kr)$/.test(roots[at-1])));
 const question=i>=0&&(roots[i+1]==='neg'||roots[i-1]==='neg'&&/\b(kya|will)\b/.test(t)&&!/\b(mat|mt|matt)\b/.test(t))&&/\b(hoga|hogi|honge|hota|hoti|hogi|kya|will)\b/.test(t)&&!/\b(agar|agr|to|toh|if)\b/.test(t);
 const absent=/\b(without|absent|gone|missing|bina|gayab|gaayab)\b/.test(t)||/\bneg (ho|hota|hoti|hua|hoga|hogi|rahe|rhe|raha|mile|milta|h)\b/.test(roots.join(' '));
 const inactive=/\b(neg (?:chal|kare|kren|work|run|function|operat)\w*|kam (karna )?chh?od\w*|kam karna chhor\w*|ceases? to work)\b/.test(roots.join(' '));
 return {cut:i>=0||absent||inactive,keep:neg(i),noOpen:neg(o),question,opened:o>=0};
}
function stateRequest(t,x,pack,sc){
 const names=Object.values(x.states||{}),chosen=[];
 const T=t.split(' ').map(simple).join(' ');
 const has=re=>re.test(T),states=pack.state_words||{};
 const of=g=>names.find(n=>(states[g]||[]).some(s=>norm(n)===norm(s)));
 const one=(...gs)=>gs.map(of).find(Boolean);
 const half=has(/\b(half\w*|adha|adhi|adhura|partly|thoda\w*|partial\w*)\b/);
 const flat=has(/\b(pich\w*|pchk\w*|flat|puncture\w*|deflat\w*|khali|empty|nikal\w*|nikl\w*|leak\w*|ghat\w*|kam|nikle|nikle?gi|loss|lose|loses|lost|less|bahar jane|bahar nikal|hata\w*|sukh\w*)\b/);
 const fill=has(/\b(bhar\w*|bhr\w*|ful\w*|phul\w*|inflate\w*|ful|tan\w*|tight|upright|firm|badha\w*|more|refil\w*|pump\w*|extra|zyada|jyada|de du|dal\w*)\b/);
 const narrow=has(/\b(sik[ou]\w*|skd\w*|narrow\w*|shrink\w*|contract\w*)\b/);
 const direct=names.find(n=>contains(t,n));
 let result;
 const reversed=has(/\b(?:mat|mt|nahi|nhi|na|never|not) (?:nikal|nikl|bhar|inflate|deflate|kam|sikud|pichak|ghat|phul|ful|dal|ghata|badha)\w*\b|\b(?:nikal|bhar|sikud|pichak|ghat|phul|dal)\w* (?:na|mat|mt|nhi|nahi)\b/);
 if(reversed&&!half){
   if(flat||narrow)result=one('full','open');
   else if(fill)result=one('empty','closed');
   return result?[result]:[];
 }
 if(half||narrow||has(/\b(reduce|decrease|smaler|kam)\b.*\b(width|opening|size)\b/))result=one('narrow','empty');
 else if(sc.keep)result=one('open','full');
 else if(sc.noOpen)result=one('closed','empty');
 else if(sc.cut&&of('closed'))result=of('closed');
 else if(sc.opened&&of('open'))result=of('open');
 
 else if(has(/\b(lipat\w*|lipt\w*|lapet\w*|curl\w*|rol\w*)\b/))result=one('curl');
 else if(has(/\b(murjh\w*|wilt\w*|limp|dhil\w*|latak\w*|latk\w*|droop\w*)\b/))result=one('hang','loose','empty');
 else if(flat)result=one('empty','loose','closed','hang');
 else if(fill)result=one('full','open');
 // a state denied by its own name ("agar lipte na hote") is the other state, never that one
 const inkaar=direct&&new RegExp(`\\b${norm(direct)} (?:na|nahi|nhi|mat|not)\\b|\\b(?:na|nahi|nhi|not) ${norm(direct)}\\b`).test(t);
 if(inkaar)result=names.find(n=>n!==direct);
 result=result||direct;
 if(result)chosen.push(result);
 if(sc.question&&of('closed')&&of('open'))return [of('closed'),of('open')];
 if(!result&&(/\b(show|dikha\w*|badal\w*|change|dusri|doosr\w*|alag|what|kya|kaisa|ulta|opposite|halat|state)\b/.test(T)||x.aliases.some(a=>norm(a)===t))){
  return [...new Set([one('full','open','hang'),one('empty','closed','loose','curl')].filter(Boolean))];
 }
 return chosen;
}
function equal(a,b){
 return !!a&&!!b&&Object.keys(a).length===Object.keys(b).length&&Object.keys(a).every(k=>a[k]===b[k]);
}
const make=(text,k,kind,ids,act,p,view)=>({schema:'bie.badlav/1',sawaal:text,kahan:{...k},
 samjha:{kism:kind,cheez:ids,pakka:p,ya:[]},badlav:[act],dikhao:view,nateeja:{},bol:[],wapas:k.n});
function refuse(t,k){
 return {...make(t,k,intent(norm(t)),[],{kya:'kuchh_nahi'},0,'phir'),bol:[NA]};
}
function apply(form,pack){
 const k=form.kahan||{},no=()=>refuse(form.sawaal,k);
 if(form.schema!=='bie.badlav/1'||k.film!==pack.film||!(form.samjha?.pakka>=.8&&form.samjha.pakka<=1)
   ||!Number.isInteger(k.n)||k.n<1||form.badlav?.length!==1||!['film','game','notes','3d','3D','khel','panna'].includes(k.jagah))return no();
 const a=form.badlav[0],row=pack.rows.find(r=>equal(a,r.action));
 if(!row||!row.allowed.includes(form.samjha.kism)||typeof form.samjha.pakka!=="number")return no();
 const ids=[a.kis,a.saath].map(v=>pack.things.find(x=>x.kis===v)?.id).filter(Boolean);
 if(JSON.stringify(ids)!==JSON.stringify(form.samjha.cheez))return no();
 return {...make(form.sawaal,k,form.samjha.kism,ids,{...a},form.samjha.pakka,row.dikhao),
   nateeja:JSON.parse(JSON.stringify(row.nateeja)),bol:[...row.bol]};
}
function samjho(text,k,pack){
 const t=norm(roman(String(text||'')).replace(/([a-z])-(?=\d)/ig,'$1 ')),no=()=>refuse(text,k),has=re=>re.test(t);
 if(!t||!pack||pack.film!==k.film||!Number.isInteger(k.n)||k.n<1||String(text).length>200)return no();
 const items=pack.things,{tokens,hits,used}=match(t,items);
 // Allow words of a film's multiword name to move around a verb, but require all of them.
 for(const obj of items)if(!hits.some(h=>h.group.includes(obj))){
  const parts=words(obj.kis).filter(w=>w.length>2&&!misc.has(w));
  if(parts.length>=2&&parts.every(w=>tokens.some(y=>closeToken(y,w)>=4))){
   hits.push({i:tokens.findIndex(y=>closeToken(y,parts[0])>=4),group:[obj],grade:4});
  }
 }
 const other=items.flatMap(x=>[...(x.values||[]).flatMap(v=>v.aliases),...Object.values(x.count||{}).flat()]);
 const lex=pack.language||{};
 const mediums=lex.medium||[],tools=lex.tools||[];
 const ok=new Set([...misc,...mediums,...tools,...words('kabhi kaafi manner thodi thoda kafi jyaada jada poori poore pura thick ekdam kaise dikhega kaisa kam thori halke khali isme ismein usme usmein kispe thaa nahi inke unke iske uske inko unko middle point location jagah sthan level place position side taraf surface par above below poora pura puri poori bilkul ekdam kaafi zyada jyada normal fully total entirely thoda kam badha ghat bhar bharna daal dal chhod nikal nikalna khol khula chalu start shuru rukne roke phir dobara velocity speed acceleration force time duration distance rate'),...items.flatMap(x=>words(x.base)),...words([...(pack.terms||[]),...(pack.extra_terms||[]),...other].join(' '))]);
 // Unknown content words or unsupported units are not a license to guess from a touch.
 const chosen=items.find(x=>x.id===k.cheez)||items.find(x=>x.host===k.cheez);
 const here=items.filter(x=>x.lines.includes(k.n));
 const named=[...new Set(hits.flatMap(h=>h.group))];
 let xs=hits[0]?.group||(chosen?[chosen]:here.length?here:items.length===1?items:[]);
 if(!hits.length&&k.cheez&&!chosen)return no();
 const offered=[],kind=intent(t),claim=has(/\b(na|right|correct|sahi|isn t)$/);
 const sc=scope(t),why=has(/\b(why|kyu[n]?|kyon|kyo|q|vajah|wajah|reason|karan|kaaran)\b/);
 const compare=has(/\b(far[aqk]*|fark|farq|antar|alag|compare|difference|different|vs)\b/);
 const from=has(/\b(pichhl\w*|pichl\w*|pichhe|peeche|previous|preceding|supplier|suppl(?:y|ies|ied)|upstream|pehle|pahle|before|kisse|kisne)\b/)||has(/\b(kahan?|kahaan|kidhr|kidhar|kdr|kha|kahn) se\b|\b(from|leta|leti|lata|aata|aaye|aya|milta|milti|mila|comes|source|input|receives?|gets?|provider|previous)\b/);
 const dest=has(/\b(kahan?|kahaan|kidhr|kidhar|kdr|kha|kahn|jata|jaata|deta|deti|dega|give[sz]?|goes|where|destination|bhej\w*|pahunch\w*|next|send[sz]?|output|agla|agli|aage|transfer|follows?|downstream|baad)\b|\bke baad (?:kaun|kon|kya|kise|kisko)\b/);
 const vague=has(/\b(ye|yeh|kya|what|this|it|isko|dikha\w*|show|kaise|how|agar|if)\b/);
 const nums=tokens.filter((w,i)=>!used.has(i)&&/^[-+]?\d+(\.\d+)?$/.test(w));
 const second=hits[1]?.group||[];
 const grounded=words(pack.rows.map(r=>[r.nateeja.q,r.nateeja.en,r.nateeja.frame?.text].join(' ')).join(' '));
 const licensed=tokens.map((w,i)=>used.has(i)||ok.has(w)||grounded.includes(w)||/^(bandh?|bnd|band|hat|hta|hatt|hata|rok|ruk|mt|mat|nahi|matt|naa|phir|fir|nhi|yeh|dubara|dobara|input|supply|bandh|again|fully|poora|aadha|adhaa|mu+h|dono|dono[nm])$/.test(w)||/^[-+]?\d+(\.\d+)?$/.test(w));
 const unknown=tokens.filter((w,i)=>!licensed[i]);
 const newNoun=tokens.some((w,i)=>{
   if(licensed[i]||/^(pura|puri|poora|bhar|bahar|side|jagah)$/.test(w)||/(?:ne|na|nein|te|ta|ti|kar|ana|ayi|egi|ega|gi|enge|aana|ake|aake|aakar|yega|yegi)$/.test(w)||/^(agar|matt?|mt|koi|jab|bilkul|phir|fir|bhai|sir|please|zara|jara|uski|thoda|shayad|yeh?|kyu\w*|kisi|kaun\w*|kuchh?|wajah|vajah|aisa|kaise|kaisi|kit\w*)$/.test(w))return false;
   return /^(ka|ki|ke|ko|pe|par|wali|wale|wala|mein|me|off|band|bnd|hatao|chalu|price|rate)$/.test(tokens[i+1]||'') ||
    i===0&&/^(bandh?|bnd|close|block|remove|open|stop)$/.test(w) && !licensed[i+1] && !!tokens[i+1]&&!/^(k[ar]|kr|h|hu|th|ni|nh|na|mt|mat|hog|ho)/.test(tokens[i+1]);
 });
 const unsupported=w=>(lex.unsupported||[]).some(word=>word.endsWith('*')?w.startsWith(word.slice(0,-1)):word===w);
 if(tokens.some((w,i)=>!used.has(i)&&unsupported(w)&&!grounded.includes(w)&&!(w==='rate'&&has(/\bplayback\b/))))return no();
 if(has(/\b(kaun tha|chemical formula|time table|psi pressure)\b/))return no();
 if(newNoun&&(!hits.length||tokens.some((w,i)=>!licensed[i]&&/^(ka|ki|ke|ko|mein|me|pe|par|wali|wale)$/.test(tokens[i+1]||''))))return no();
 if(hits.length>4||nums.length>1)return no();
 // An unknown subject before a verb must not inherit the last tap. Allow a new verb
 // or degree phrase while keeping the identity check separate from vocabulary.
 const freeStart=/^(mat+|mt|ye|ise|abhi|isko|pura|ekdam|bohot|bahut|thod\w*|dhire|halka|thik|jldi|jaldi|kam|jada|z[a-z]*ra|phir|bilkul|z[a-z]*da|ekdum|dubara|dobara|aage|hat\w*|kar\w*|band\w*|nikal\w*|bhar\w*|rok\w*|ruk\w*|siku\w*|pich\w*|phul\w*|dheere|tight|ful\w*|deflat\w*|infl\w*|open|flat|show|switch|stop|feel|reduce|restore|suppose|thora|wapis|kaise|kyo\w*|kitni|kitna|kyu\w*|khol\w*|close|remove|add|more|less|increase|decrease|zara|poora|sari|sara|saari|saara|zyada|fir|pressure)$/;
 if(!named.length&&chosen&&!licensed[0]&&!freeStart.test(tokens[0])&&
   /^(?:se|mein|me|ke|par|ka|ki|ko|pe|nikal\w*|bhar\w*|band\w*|bnd|hata\w*|height|upar|pressure|off|nai|na|nahi|ruk\w*|pichak\w*)$/.test(tokens[1]||''))return no();
 if(!named.length&&chosen&&tokens.some((w,i)=>!licensed[i]&&i>0&&!freeStart.test(w)&&/^(height|upar|se|ko|mein|par|me|off|band|bnd|nikal\w*)$/.test(tokens[i+1]||'')&&!/(?:te|ne|ega|egi|en|kar|ke|se|ed|ing)$/.test(w)))return no();
 if(has(/\b(kaam kya|kya kaam|function of|used for|use kya|matlab|meaning|definition)\b/)&&!pack.rows.some(r=>r.nateeja.q&&norm(r.nateeja.q)===t))return no();
 if(hits.length>1&&sc.keep&&sc.cut&&hits[1].group.some(y=>y.kind==='ghatna')&&scope(tokens.slice(hits[1].i+1).join(' ')).cut)return no();
 if(!named.length&&tokens.length>1&&!licensed[0]&&/^(na|nahi|ni|nhi|gayab|hat|hata|bnd|rok|close|ruk|bandh?)$/.test(tokens[1])&&!/^(agar|agr|matt?|mt|bilkul|yeh?|kabhi|abhi|filhal|poora|pura|zara|jara|khaali|sirf|phir|fir|ab|aadha|please|kyu[n]?|aise|jab|dubara|ekdum)$/.test(tokens[0]))return no();
 if(has(/\b(energy|gravity) (?:kitni|kitna|how much)/)&&!hits.length&&!chosen)return no();
 function offer(x,op,cls,extra={},y=null){
   const a={kya:op,kis:x.kis,...extra},r=pack.rows.find(r=>equal(r.action,a));
   if(!r||!r.allowed.includes(cls)||offered.some(o=>equal(o.form.badlav[0],a)))return;
   const form=make(text,k,cls,y?[x.id,y.id]:[x.id],a,1,r.dikhao);
   offered.push({label:r.nateeja.en||r.label,form});
 }
 function finish(){
   if(offered.length===1){
     const f=offered[0].form;
     f.samjha.pakka=hits.length?(hits[0].grade===5?.95:.86):chosen?.91:.82;
     f.check=claim||has(/\b(zero|sab|bhi|kabhi)\b/);
     return f;
   }
   if(offered.length!==2)return no();
   const f=make(text,k,offered[0].form.samjha.kism,[],{kya:'kuchh_nahi'},.5,'phir');
   f.samjha.ya=offered.map(o=>({kism:o.form.samjha.kism,cheez:o.form.samjha.cheez}));
   f.choices=offered;return f;
 }
 if(pack.rows.some(r=>r.nateeja.op)){
   const best=evidence(t,k,pack,named,chosen,here);
   if(best.length){
     const pick=best[0],d=pick.r.nateeja;
     const changing=xs.some(x=>x.states&&stateRequest(t,x,pack,sc).length);
     if(pick.rank===100||why||compare||!changing||pick.rank>=6.5&&(hits.length>1||from||dest||has(/\b(kaise|what|theek|kya|agar|if|how)\b/))){
       for(const c of best.filter(e=>pick.rank-e.rank<.55).slice(0,2)){
         const src=c.r.nateeja;
         offer(c.x,src.op,src.kism,{n:src.n});
       }
       if(offered.length)return finish();
     }
   }
 }
 if(why&&xs.some(x=>x.photo||x.kind==='lesson'))return no();
 if(unknown.length>=2&&!named.length&&has(/\b(what|why|how|kyun|kese|kaise|kya)\b/)&&!(sc.cut||sc.opened||from||dest||compare))return no();
 // Empirical action families are bounded by the scene. Unmarked quantities never invent presets.
 const presetMention=items.some(x=>x.values?.some(v=>v.aliases.some(a=>contains(t,a))));
 if(!hits.length&&!chosen&&unknown.length>=3&&!has(/\b(throw|upar|height|roof|chhat|slow)\b/)&&!presetMention)return no();
 if(chosen&&xs.includes(chosen))xs=[chosen];
 if(!hits.length&&!chosen&&items.length===1&&!items[0].lines.includes(k.n)&&!has(/\b(time|speed|velocity|height|peak|motion|roof|top|acceleration|m s)\b/)&&!items[0].values?.some(v=>v.aliases.some(a=>contains(t,a))))return no();
 if(chosen&&chosen.photo&&named.length===1&&!named.includes(chosen)&&chosen.photo===named[0].photo&&
    (hits[0].grade<4||(![named[0].kis,named[0].label].some(n=>contains(t,n))&&named[0].kis.split(' ').length===1&&chosen.kis.split(' ').length>1))&&
    !named[0].aliases.some(a=>contains(t,a)&&norm(a).split(' ').length>1))xs=[chosen];
 if(!named.length&&!chosen&&xs.length>1){
    const herePhoto=xs.filter(x=>x.photo&&x.photo===pack.where?.[k.n]);
    if(herePhoto.length)xs=herePhoto;
 }
 if(!named.length&&chosen?.kind==='ghatna'&&tokens.length>1&&!licensed[0]&&
    !/^(bilkul|mat+|mt|agar|agr|zara|jara|abhi|ruk\w*|bnd|bandh?|hata\w*|nhi|na|phir|if|without|please|rok\w*|off|stop|remove|block|agla|input|next|disable|on)$/.test(tokens[0])&&sc.cut&&!/(ega|egi|oge|oge|ega|enge|ana|ata|aya|kar)$/.test(tokens[0]))return no();
 if(has(/\b(kaun|who)\b/)&&!hits.length&&unknown.length>=2)return no();
 for(const x of xs){
  if(x.kind==='ghatna'){
   if(nums.length)continue;
   if(sc.question){
     offer(x,'band','agar_na');offer(x,'asli','agar_na');
   }else if(sc.keep||sc.opened&&!sc.cut||has(/\b(chalta rahe|keep running|running normally|unblocked|asli|original)\b/)&&!sc.cut){
     offer(x,'asli','agar_na');
   }else if(kind==='number'&&!sc.cut)continue;
   else if(sc.cut||sc.noOpen||has(/\b(disable\w*|deactivat\w*|jam|tod\w*|nikal\w*|missing|hata\w*)\b/)){
     if(why&&second.length===1){
       const order=hits[1].i;
       const reverse=has(/\b(kyu[n]?|why)\b/) && /\b(rok|hat|band|off|block)/.test(tokens.slice(order+1).join(' ')) &&
          !/\b(rok|hat|band|off|block)/.test(tokens.slice(0,order).join(' '));
       const [source,target]=reverse?[second[0],x]:[x,second[0]];
       offer(target,'kyun','kyun',{se:source.kis});
     }else if(why&&k.cause&&k.cause!==x.kis){
       offer(x,'kyun','kyun',{se:k.cause});
     }else if(why&&has(/\b(ruk\w*|stop\w*)\b/)&&!has(/\b(agar|if|without|band|off|hata\w*)\b/)){
       continue;
     }else{
       let group=[x];
       if(second.length&&has(/\b(aur|or|ya|and)\b/)&&!compare)group.push(...second);
       for(const a of group)offer(a,'band','agar_na');
     }
   }else if(why&&k.cause&&k.cause!==x.kis)offer(x,'kyun','kyun',{se:k.cause});
   else if(compare&&second.length){
     for(const a of second)if(a!==x)offer(x,'tulna','farak',{saath:a.kis},a);
   }else if(from||dest)offer(x,'raasta',from?'kahan_se':'kahan_gaya',{disha:from?'in':'out'});
   else if((vague&&!has(/\b(khatam|galat|price|chahiye|kharab)\b/))||has(/\b(raasta|path|route|direction)\b/)||t===norm(x.kis)){
     if(unknown.length<=1){offer(x,'raasta','kahan_se',{disha:'in'});offer(x,'raasta','kahan_gaya',{disha:'out'});}
   }
  }else if(x.kind==='gati'){
   const preset=x.values.find(v=>v.aliases.some(a=>contains(t,a)));
   const speed=String(text).match(/([+-]?\d+(?:\.\d+)?)\s*m\s*\/\s*s\b/i);
   const top=has(/\b(?:turning point|instant of reversal|highest point)\b/)||has(/\b(peak|top|highest|upar|upr|maximum|max|oonch\w*|unch\w*|shikhar|upri|apex)\b/),roof=has(/\b(roof|chhat|chat|chath|chatt|chhatri)\b/);
   const height=has(/\b(height|high|rise|ucha|utha|unchi|uncha|ooncha|uchai|unchai|oonchai|chadh\w*|chad\w*|bulandi|hgt)\b/);
   const slow=has(/\b(?:replay|playback|slo mo|slow|slower|dheere|dhire|dhimi|ahista)\b/)&&has(/\b(?:half|adhi|aadhi|kam|dhimi|slow|dheere|slower|dhire|ahista|slo)\b/);
   if(speed&&preset||speed&&/\/\s*s\s*(?:²|\^2|2|\/)/i.test(text))continue;
   if(speed&&has(/\b(acceleration|a)\b/)&&!has(/\bthrow\b/))continue;
   if(speed)offer(x,'value','agar_na',{gun:'v0',maan:String(Number(speed[1]))});
   else if(preset&&!nums.length)offer(x,'value','agar_na',{gun:preset.gun,maan:preset.maan});
   else if(preset||nums.length&&!claim)continue;
   else if(slow||has(/\b(slow|slower|slo|dheere|dhire|dhimi|aahista|ahista)\b/))offer(x,'dheere','kya');
   else if((compare&&roof)||(height&&nums.length&&claim))offer(x,'tulna',compare?'farak':'kya',{saath:'height'});
   else if(top&&has(/\b(acceleration|a|velocity|speed|v|tvaran|tvarn|twaran|twrn|veg)\b/))offer(x,'gino',why?kind:claim?'kya':'number',{gun:has(/\b(acceleration|a|tvaran|tvarn|twaran|twrn)\b/)?'a':'v'});
   else if(has(/\b(time|seconds?|kab|der|long|samay|waqt|hits?|lands?|giregi|duration|av[a]?dhi|niche|neeche|gira|girti|gire|late|laut\w*|chhoo\w*)\b/))offer(x,'gino',claim?'kya':'number',{gun:'kab'});
   else if(roof||height||top)offer(x,'gino','number',{gun:roof?'rise':'ucchtam'});
   else if(vague&&!unknown.length){for(const gun of ['ucchtam','kab'])offer(x,'gino','number',{gun});}
  }else if(x.kind==='trajectory'&&!nums.length){
   const gun=has(/\b(acceleration|a)\b/)?'a':has(/\b(velocity|v)\b/)?'v':has(/\b(x|position|jagah|kahan)\b/)?'x':null;
   if(gun)offer(x,'gino','number',{gun});
   else if(has(/\b(dheere|slow|dhire)\b/))offer(x,'dheere','kya');
  }else if((x.kind==='vastu'||x.photo)&&!nums.length){
   for(const avastha of stateRequest(t,x,pack,sc))offer(x,'state','agar_na',{avastha});
  }else if(x.kind==='kit'){
   const el=Object.keys(x.count).find(id=>x.count[id].some(a=>contains(t,a)));
   if(has(/\b(rotate|spin|guma|ghuma\w*|palat\w*|turn|ghum\w*|angle)\b/)||has(/\b(peeche|piche|behind|andar|side)\b/)&&has(/\b(dikha\w*|dekh\w*|show|see|look|kya hai)\b/))offer(x,'andar','kya');
   else if(el||has(/\b(atoms?|paramanu|ginti|count)\b/))offer(x,'gino',claim?'kya':'number',{gun:el||'atom'});
   else if(vague&&x.rotate&&!unknown.length){offer(x,'andar','kya');offer(x,'gino','number',{gun:'atom'});}
  }
 }
 return finish();
}
const api={samjho,apply,NA};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
else root.BIESamajh=api;
})(globalThis);
