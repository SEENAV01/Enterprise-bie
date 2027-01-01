"""(Astra's Kaam 42, second part, 2 January 2027; joined by Claude.) Discover actions from the film's own objects, shot diary, state maps and lesson.
The only portable inputs are common language and model units / alternatives.
"""
import json
import re
import unicodedata
from pathlib import Path
from copy import deepcopy
from . import vastu
from .saancha import gati
from .shak import KISM

HERE = Path(__file__).parent


def load(p, default=None):
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else ({} if default is None else default)


def key(t):
    return ' '.join(re.findall(r'[^\W_]+', unicodedata.normalize('NFKC',str(t)).casefold()))


def trim(t):
    return key(t.split('(')[0])


def unique(it):
    return list(dict.fromkeys(v for v in it if v))


def aliases(seq, lex):
    names = list(seq)
    for a in list(seq):
        w = trim(a)
        if not w:
            continue
        names.extend([w,w.replace(" ","")])
        if len(w)==2 and w.isalpha() and a.isupper():
            names.append(" ".join(w))
            if re.fullmatch('[a-z]{2}', w):
                said=[lex['letterNames'][ord(ch)-97] for ch in w]
                names.extend(["".join(said)," ".join(said)])
        if len(w.split())>1:
            tail = w.split()[-1]
            if len(tail)>=3 and len(w.split())>=3 or any(c.isdigit() for c in tail):
                names.append(tail)
            if tail in ('i','ii','iii','iv'):
                stem = w.rsplit(' ',1)[0]
                num = str(('i','ii','iii','iv').index(tail)+1)
                names.extend([stem,stem+' '+num,stem+num])
        if w.endswith('s') and len(w)>4:
            names.append(w[:-1])
    base = {key(n) for n in seq if n} | {trim(n) for n in seq if n}

    for group in lex['spoken']:
        if any(key(a) in base for a in group):
            names.extend(group)
    return unique(names)


def motion_source(folder, info, meta, given):
    if given:
        return given, None
    for k in ('gati.json','motion.json'):
        m=load(folder/k)
        if m.get('gati'):
            return m,None
    if isinstance(info.get('gati'),dict) and info['gati'].get('gati'):
        return info['gati'],None
    head = str(meta.get('heading') or info.get('heading') or '')
    options = [(m,name) for name in gati.sab() for m in [gati.lao(name)]
               if head and head in m.get('heading',[]) or name==info.get('model')]
    return options[0] if len(options)==1 else ({},None)


def auto(folder, *, parchi=None, model=None):
    folder=Path(folder)
    lex=load(HERE/'tutor_boli.json')
    f=load(folder/'film.json')
    c=load(folder/'chhaya.json')
    soch=load(folder/'soch.json')
    maps=load(folder/'maps.json').get('worlds',{})
    flips=load(folder/'flips.json').get('lines',{})
    pool=f.get('cheezein',{})
    names={trim(n):i for i,x in pool.items() for n in x.get('names',[]) if trim(n)}
    def match(t):
        return names.get(trim(t))
    def base(i):
        return (pool.get(i,{}).get('names') or [i])[0]
    shots=f.get('shots',[])
    lines={}
    for shot in shots:
        for j,s in enumerate(shot.get('sentences',[])):
            n=len(lines)+1
            lines[n]=dict(shot=shot['id'],idx=j,world=shot['title'],text=s.get('roman') or s.get('text',''))
    tags={r['n']:r for r in c.get('lines',[])}
    pal={r['n']:r.get('pal',[]) for r in soch.get('lines',[])}
    for n,r in lines.items():
        r['world']=tags.get(n,{}).get('duniya') or r['world']
    things={}
    def use(i,kind='lesson',name='',other=(),**props):
        entity=pool.get(i,{})
        if i not in things:
            name=name or base(i)
            pretty=lex['display'].get(name,name)
            tokens=[name,pretty,*entity.get('names',[]),*other]
            if '.' in i:
                tokens.append(i.split('.')[-1].replace('-',' '))
            things[i]=dict(id=i,kis=name,label=pretty,aliases=aliases(tokens,lex),kind=kind,
                lines=sorted({int(v) for v in entity.get('lines',[])}|
                    {n for n,t in tags.items() if any(match(y)==i for y in t.get('cheezein',[]))}))
        obj=things[i]
        if obj['kind']=='lesson':
            obj['kind']=kind
        obj.update(props)
        return obj
    spec={'things':[],'photos':{},'sources':[],'state_words':lex['state_words'],'tips':[],
          'terms':unique(n for o in pool.values() for n in o.get('names',[])),
          'where':{str(n):t['world'] for n,t in lines.items()}}
    # A chain part that is not tagged by the writer still has a source id in the slip.
    entries=load(folder/'dhaara.json').get('khel',[])
    slips=[(j,x['parchi']) for j,x in enumerate(entries) if x.get('parchi',{}).get('hisse')]
    if parchi is None and slips:
        spec['parchi'],parchi=slips[0]
    if parchi is None:
        parchi=next((s['ghatna']['parchi'] for s in shots if (s.get('ghatna') or {}).get('parchi',{}).get('hisse')),None)
    if parchi:
        if 'parchi' not in spec:
            spec['_parchi']=parchi
        spec['terms']+=unique(v.get('naam',k) for k,v in parchi.get('cheez',{}).items())
        for h in parchi['hisse']:
            name=h['naam']
            loc=h.get('kahan') if isinstance(h.get('kahan'),str) else ''
            i=match(name) or match(loc) or loc or name
            if i in things and things[i]['kis']!=name:
                i=name
            obj=use(i,'ghatna',name,[loc])
            if loc and len(name)>len(loc) and obj['label']==name:
                obj['label']=loc
            src=re.search(r'\bline\s*(\d+)',h.get('srot',''))
            if src and not obj['lines'] and int(src[1]) in lines:
                obj['lines']=[int(src[1])]
    m,mid=motion_source(folder,f,c,model)
    if m:
        if mid:
            spec['model']=mid
        else:
            spec['_model']=m
        for name,segments in m.get('gati',{}).items():
            tag=m.get('cheezein',{}).get(name,{})
            keys=unique([name,tag.get('chhota'),(tag.get('naam') or '').split(',')[0]])
            options=[i for i,z in pool.items() if any(trim(y)==trim(k) or trim(y).endswith(' '+trim(k))
                     for y in z.get('names',[]) for k in keys)]
            i=next((match(k) for k in keys if match(k)), options[0] if len(options)==1 else None)
            if not i and pool or not segments:
                continue
            i=i or name
            if i in things:
                continue
            seg=segments[0]
            vertical=(len(segments)==1 and seg['t'][0]==0 and gati.num(seg.get('a',0))<0
                      and gati.num(seg.get('v0',0))>=0 and gati.num(seg.get('x0',0))>0
                      and gati.nikalo(m,{'kab':name,'x':0}) is not None)
            obj=use(i,'gati' if vertical else 'trajectory',name,keys,
                    label=tag.get('chhota',name).capitalize())
            if vertical:
                obj.update(deepcopy(lex['motion']))
    # Pair picture state names with the *exact* clip index, including reverse transitions.
    for w,mapping in maps.items():
        labels=mapping.get('haalat_naam') or {}
        available={mapping.get('picture'),*(mapping.get('haalat_at') or {})}
        if not labels or len(available)<2:
            continue
        refs={}; timeline={}; owners={}; touches={}
        for n,r in lines.items():
            if r['world']!=w:
                continue
            ids=flips.get(f"{r['shot']}|{r['idx']}",[])
            for j,file in enumerate(ids):
                pid=Path(file).stem
                if pid not in labels or pid not in available:
                    continue
                state=labels[pid]
                refs.setdefault(state,dict(shot=r['shot'],sentence=r['idx'],frame=j,picture=pid))
                timeline.setdefault(str(n),[]).append(state)
                alt=mapping.get('haalat_at',{}).get(pid,{})
                areas={**mapping.get('areas',{}),**alt.get('areas',{})}
                at={**mapping.get('at',{}),**alt.get('at',{})}
                for place in [*at,*areas]:
                    i=match(place)
                    if not i:
                        continue
                    box=areas.get(place,{}).get('box')
                    point=at.get(place)
                    if not box and point and len(point)==2 and isinstance(point[0],(int,float)):
                        px,py=point
                        box=[px-5,py-7,px+5,py+7]
                    if box:
                        touches.setdefault(state,{})[i]=box
            spoken=tags.get(n,{}).get('cheezein',[])
            for k,name in enumerate(spoken):
                i=match(name)
                if not i or name not in mapping.get('at',{}):
                    continue
                weight=1+3*(k==0)+5*(len(ids)>1)+3*(trim(w)==trim(name))
                owners[i]=max(owners.get(i,0),weight)
        if len(refs)<2:
            continue
        if not owners:
            owners={match(k):1 for k in mapping.get('at',{}) if match(k)}
        spec['photos'][w]=dict(refs=refs,timeline=timeline,boxes=touches)
        for i,weight in owners.items():
            if weight < min(max(owners.values()), 6 if len(refs)==2 else 4):
                continue
            # An object that only occurs on an illustration does not inherit its state.
            if not any(match(t)==i for n in timeline for t in tags.get(int(n),{}).get("cheezein",[])) and tags:
                continue
            # A rotating bystander does not own the open/closed state of its scene.
            actions={m.get('kriya') for ln,frames in timeline.items() if len(frames)>1
                     for m in pal.get(int(ln),[]) if match(m.get('cheez',''))==i}
            if actions=={'ghoomna'}:
                use(i)
                continue
            x=use(i,'photo')
            if x.get('_rank',-1)<weight:
                x.update(photo=w,states={label:label for label in refs},_rank=weight)
    # Reuse source questions and explanations. No generated scientific answers.
    for a in (soch.get('shak') or {}).get('sawaal',[]):
        i=match(a['cheez'])
        if not i or a['n'] not in lines or a.get('kism') not in KISM or not a.get('a'):
            continue
        use(i)
        spec['sources'].append(dict(op='shak',id=i,n=a['n'],kism=a['kism'],q=a['q'],
                en=a.get('q_en',''),answer=a['a'],screen=a.get('a_en',''),frame=lines[a['n']]))
    for thought in soch.get('baatein',[]):
        for a in thought.get('kyun',[]):
            n=a['n']
            if n not in lines:continue
            w=lines[n]['world']
            source=tags.get(n,{})
            objs=unique([match(k) for k in source.get('cheezein',[])]+[match(k.get('cheez','')) for k in pal.get(n,[])])
            for i in unique(objs+[i for i,x in things.items() if x.get('photo')==w]):
                use(i)
                spec['sources'].append(dict(op='kyun',id=i,n=n,kism='kyun',q=source.get('dekhna',''),
                            en='',answer=a['baat'],screen='',frame=lines[n]))
    # Single aperture cards can be embedded in their depicted host. A photographed
    # transition takes priority over a related inset.
    for i,card in vastu.cards().items():
        states=card.get('avastha') or {}
        if not states or not any('khulna' in d for d in card.get('banao',[])):
            continue
        fields=set.intersection(*(set(s) for s in states.values()))
        if len(fields)!=1:continue
        field=next(iter(fields))
        if not all(isinstance(a[field],(int,float)) for a in states.values()):continue
        keys=unique(card.get('shabd',[])+[card['naam']])
        hosts=[o['id'] for o in c.get('vastu_kosh',[]) if o.get('id') in pool and any(
            ' '+key(term)+' ' in ' '+key(o.get('asli_shakal',''))+' ' for term in keys)]
        hosts+=[match(a['naam']) for shot in shots for a in shot.get('vastu',[]) if a.get('card')==i]
        host=next((h for h in hosts if h),i if i in pool else None)
        if not host or host in things and things[host].get("photo") or any(match(k) in things and things[match(k)].get('photo') for k in keys):
            continue
        order=sorted(states,key=lambda s:states[s][field])
        use(i,'vastu',card['naam'],keys,field=field,host=host,lines=pool[host]['lines'],
            states=dict(zip(['close','half','open'],order)) if len(order)==3 else {s:s for s in order},start=order[-1])
    kit=load(HERE/'molecule_kit.json')['molecules']
    for k,r in kit.items():
        i=match(r['tag']) or match(k)
        if not i or i in things and things[i]['kind']!='lesson':
            continue
        atoms=[p for p in r['parts'] if p[0]=='a']
        if not atoms or len(atoms)<2:continue
        counts={e:a for e,a in lex['elements'].items() if any(p[1]==e for p in atoms)}
        turn=len(atoms)>2 and len({p[3] for p in atoms})==1
        use(i,'kit',base(i),[k],count=counts,rotate=turn,model=k)
    for obj in things.values():
        obj.pop('_rank',None)
    spec['things']=list(things.values())
    spec['tab']=(str(f.get('title') or 'Explore')[:25].title() if spec['photos'] else 'Flight' if m else 'Atoms' if any(o.get('rotate') for o in things.values())
                 else 'Transfer' if parchi else str(f.get('title') or 'Explore')[:25].title())
    return spec
