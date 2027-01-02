"""Author interactive shots in the existing studio player, with Vastu data and threads."""
from pathlib import Path
import json, re
import sympy as S
from . import vastu, seema_kadam
from .saancha import seema as M, gati

HERE=Path(__file__).resolve().parent
def read(name):return (HERE/name).read_text(encoding='utf-8')
def cfg():return json.loads((HERE/'seema_view/drishti.json').read_text(encoding='utf-8'))
def fmt(n):return f'{float(n):.8g}'.replace('-','−')
def formula(f):
    return str(f).replace('**2','²').replace('**3','³').replace('**','^').replace('*','').replace('-','−')

def _curve(f,x,a,direction,radius):
    """Keep each open branch separate and use its limiting endpoint for drawing."""
    half=M.branch(f,x,a,direction)
    # Resolve absolute values on the open side first, including those in a quotient.
    sub={}
    for term in half.atoms(S.Abs):
        sign=S.sign(term.args[0].subs(x,a+S.Rational(direction,10**8)))
        sub[term]=sign*term.args[0]
    form=S.simplify(half.xreplace(sub))
    centre=float(a)
    start,end=sorted([centre,centre+direction*radius])
    try:return M.thread(form,x,start,end,n=96)
    except (ValueError,ZeroDivisionError):
        # When the drawn function has a hole, only the curve, never f(a), receives the limit.
        value=M.side(f,x,a,direction)[0]
        slope=M.side(S.diff(form,x),x,a,direction)[0]
        if not M.finite(value) or not M.finite(slope):raise ValueError('branch endpoint')
        inc=direction*radius/96
        pts=M.thread(form,x,*sorted([centre+inc,centre+direction*radius]),n=95)
        return sorted(pts+[[centre,float(value),float(slope)]])

def sample(row):
    label,s,point,radius=row
    x=M.symbol('x')
    f=M.expr(s,True)
    a=M.expr(point)
    v=M.at(f,x,a)
    left,right,lim,_=M.limits(f,x,a)
    d=M.differential(f,x,a)[2] if v is not None else None
    L,R=[_curve(f,x,a,side,radius) for side in (-1,1)]
    return dict(label=label,source=s,a=point,r=radius,left=L,right=R,va=M.number(v),
                limits=[M.number(left),M.number(right)],limit=M.number(lim),
                slope=M.number(d),kind=M._state(v,left,right,lim))

def product(u,v,a):
    x=M.symbol('x');k=M.expr(a)
    f,g=M.expr(u),M.expr(v)
    if not f.is_polynomial(x) or not g.is_polynomial(x) or max(S.degree(z,x) for z in (f,g))>1:
        raise ValueError('strip view uses affine lengths')
    U,V=f.subs(x,k),g.subs(x,k)
    du,dv=S.diff(f,x),S.diff(g,x)
    if min(U,V,du,dv)<=0:raise ValueError('length')
    d=S.diff(f*g,x)
    assert S.simplify(d-du*g-dv*f)==0
    return dict(label='('+formula(f)+')('+formula(g)+')' if f!=g else formula(f*g),
                a=float(k),u=float(U),v=float(V),du=float(du),dv=float(dv),rule=formula(S.expand(d)),slope=float(d.subs(x,k)))

def story(s):
    m=s['model'];raw,x,a=M._parts(m);f=M.expr(m['f']['likho'])
    y=M.at(raw,x,a);h,q=M.quotient(raw,x,a);simple=S.cancel(q)
    speed=M.differential(raw,x,a)[2]
    generated=[dict(likho=str(v),niyam=rule,kyun=why)for rule,why,v in zip(
        ['chord','h_se_baato','h_ko_0'],m['reasons'],[q,simple,speed],strict=True)]
    m['kadam']=generated
    checks=seema_kadam.jaanch(m)
    if any(v['status']!='sahi' for v in checks):raise ValueError(checks)
    terms={'a':fmt(a),'speed':fmt(speed),'y':fmt(y),'f':formula(m['f']['likho'])}
    if 'sides' in s:
        src=product(*s['sides'],a)
        if S.simplify(f-M.expr(s['sides'][0])*M.expr(s['sides'][1]))!=0:raise ValueError('length model')
        terms.update(u=fmt(src['u']),v=fmt(src['v']),rule=src['rule'])
        case='linear' if S.simplify(speed-src['u']*src['dv']-src['v']*src['du'])==0 else None
    else:
        lo,hi=m['f']['se'],m['f']['tak']
        delta=(a-lo)/2
        centre=a-delta/2
        key=m['id']
        g={'gati':{key:[{'t':[lo,hi],'x':[str(n) for n in reversed(S.Poly(f,x).all_coeffs())]}]}}
        motion=gati.secant_table(g,key,str(centre),[str(delta)])[0]
        assert S.Rational(gati.v(g,key,str(a)))==speed
        avg=(y-M.at(raw,x,M.expr(lo)))/(a-lo)
        delta_y=S.expand(q*h)
        if S.expand(delta_y-speed*h-simple.coeff(h)*h**2)!=0:raise ValueError('quadratic step required')
        terms.update(linear=fmt(delta_y.coeff(h)),extra=fmt(delta_y.coeff(h,2)),avg=fmt(avg),prior=fmt(motion[3]),span=fmt(delta),near=fmt(motion[-1]),
                     slopeExpr=fmt(speed)+' + '+fmt(simple.coeff(h))+'h')
        src=sample([formula(m['f']['likho']),str(f.subs(x,M.symbol('x'))),float(a),float(min(a-lo,hi-a))])
        src.update(heights=gati.namune(g,key,121),avg=float(avg),step=float(delta),window=[lo,hi])
        case={-1:'less',0:'equal',1:'more'}[int(S.sign(speed-avg))]
        terms['comparison']={'less':'below','equal':'equal to','more':'above'}[case]
    s['index']=next(i for i,v in enumerate(s['choices']) if v['case']==case)
    s['choices']=[v['label'] for v in s['choices']]
    s['check']=s['check'].format(**terms)
    s['heading']=s['heading'].format(**terms)
    s['steps']=[[x.format(**terms) for x in row] for row in s['steps']]
    s['data']=[src]
    return s

def film():
    data=cfg()
    smooth=[sample(d) for d in data['smooth']]
    sides=[sample(d) for d in data['sides']]
    area=[product(*v) for v in data['products']]
    angular=[dict(label='sin('+('x' if i==1 else fmt(i)+'x')+') / '+('x' if i==1 else '('+fmt(i)+'x)'),k=i)
             for i in data['angles']]
    views=data['views']
    for v in views:
        v['data']=dict(chord=smooth,zoom=smooth,sides=sides,area=area,sector=angular)[v['type']]
    views.extend(story(s) for s in data['stories'])
    shape=data['cards']
    cards=vastu.cards_of(shape.values())
    def part(role,name,par='',**props):
        return dict(naam=name,card=shape[role],par=par,x=50,y=42,maan=props)
    shots=[]
    for i,v in enumerate(views):
        family=v['type']
        items=[part('axis','grid',x_naam='',y_naam='',ank=0)]
        if family in ('chord','zoom','sides','trace'):
            items.extend(part('curve',name,'grid',dhaaga=1) for name in ('lo','hi','line'))
            if family in ('chord','trace'):
                items+=[part('triangle','rise','grid',ank=0,aage_naam='',upar_naam=''),part('chord','secant','grid',mool=1,nishan=0,ank=0)]
            items.extend(part('point',name,'grid',ank=0) for name in ['fixed','minus','plus'])
        if family in ('area','growth'):
            items+=[part('area','bands','grid',growth=1)]
        if family=='sector':items+=[part('triangle','angles','grid',sector=1)]
        if family=='trace':
            items+=[part('axis','worldScale',x_naam='',y_naam='',ank=0,dikhe=0),part('mark','object','worldScale')]
        items+=[dict(part('board','work',panktiyan=1,beech=1,takhta=0,aks=3.85,rang='#f0f8fd'),y=91)]
        objects=vastu.things(dict(cheezein=items))
        rendered=[dict(naam=t['naam'],card=t['card']['id'],par=t['par'],x=t['x'],y=t['y'],maan=t['maan'])for t in objects.values()]
        lines=v.get('steps') or [[v['why'],v['bol']]]
        shots.append(dict(id='S'+str(i+1),type='diagram',title=v['title'],key='',svg=read('seema_view/drop.svg') if family=='trace' else '<svg viewBox="0 0 100 56.25"></svg>',
                  sentences=[dict(en=t[0],text=t[1],roman=t[1],dur=6,zoom={'x':50,'y':50,'scale':1}) for t in lines],vastu=rendered))
    uses=json.loads((HERE/'seema_view/istemal.json').read_text(encoding='utf-8'))
    for v in views:v['uses']=[item['screen'] for item in uses if item['view']==v['type']]
    return dict(title='A closer look',shots=shots,vastu=cards,explore=views)

def build():
    pack=film()
    player=read('studio_player.html')
    # Silent export only. The original player, voice helpers and source comments are unchanged.
    player=re.sub(r'@font-face\{[^}]*\}', '',player)
    player=player.replace('lang="hi"','lang="en"').replace('<title>BIE film</title>','<title>A closer look</title>')
    player=player.replace('<head>','''<head><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; connect-src 'none'; base-uri 'none'; form-action 'none'">''')
    player=player.replace('/*__VOICE__*/',"const BIEVoice={stop(){},unlock(){},state:'idle',prefetch(){},play(_,cb){cb.fail()}};")
    player=player.replace('/*__MARKS__*/',read('studio_marks.js'))
    player=player.replace('/*__FILM__*/null',json.dumps(pack,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<','\\u003c'))
    player=player.replace('</head>','<style>'+read('seema_view/view.css')+'</style></head>')
    player=player.replace('</body>','<script>'+read('seema_view/view.js')+'</script></body>')
    player=re.sub(r'(?m)^\s*//[^\n]*|[ \t]+//[^\n]*','',player)
    player=re.sub(r'/\*.*?\*/','',player,flags=re.S)
    return player

if __name__=='__main__':
    import sys
    Path(sys.argv[1]).write_text(build(),encoding='utf-8')
