"""bie.seema/1. Exact expressions, one-sided witnesses and shared samples.
A plot window is not a domain restriction.
Plain strings are read as bounded arithmetic syntax, never evaluated as Python code.
"""
from __future__ import annotations
import ast
from functools import lru_cache
import re
import math
import sympy as S
from . import kanoon

SCHEMA='bie.seema/1'
UNKNOWN='pata nahi'
DNE='DNE'
BAD=(S.nan,S.zoo,S.oo,-S.oo)
FUN={n:getattr(S,n) for n in ('sin','cos','tan','sec','csc','cot','sqrt','Abs','sign','Eq','Ne','Piecewise','And','Or','floor','ceiling')}
FUN.update(abs=S.Abs,cosec=S.csc)
CMP={ast.Lt:S.Lt,ast.LtE:S.Le,ast.Gt:S.Gt,ast.GtE:S.Ge,ast.Eq:S.Eq,ast.NotEq:S.Ne}
POWER={'⁰':'0','¹':'1','²':'2','³':'3','⁴':'4','⁵':'5','⁶':'6','⁷':'7','⁸':'8','⁹':'9','⁻':'-'}

def symbol(name):
    if not re.fullmatch('[A-Za-z][A-Za-z0-9_]{0,30}',str(name)):
        raise ValueError('variable')
    return S.Symbol(name,real=True)

def normal(t):
    s=str(t).strip().replace('−','-').replace('×','*').replace('·','*').replace('÷','/').replace('π','pi').replace('^','**')
    s=s.replace('≤','<=').replace('≥','>=').replace('≠','!=').replace('√(','sqrt(')
    s=re.sub(r'√([a-zA-Z]|[0-9]+)',r'sqrt(\1)',s)
    trig=r'\b(sin|cos|tan|cot|sec|csc|cosec)'
    s=re.sub(trig+r'([²³⁴⁵])\s*([a-zA-Z]|\([^()]+\))',r'\1(\3)\2',s)
    s=re.sub(trig+r'\s+([0-9]+(?:\.[0-9]+)?)\s*([A-Za-z])\b',r'\1(\2*\3)',s)
    s=re.sub(r'(?<![a-zA-Z_])([a-zA-Z])\s*\(',r'\1*(',s)
    s=re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+',lambda m:'**('+''.join(POWER[c] for c in m[0])+')',s)
    s=re.sub(r'\|([^|]+)\|',r'Abs(\1)',s)
    s=re.sub(r'\b(sin|cos|tan|sec|csc|cot|cosec)\s+([a-zA-Z])\b',r'\1(\2)',s)
    s=re.sub(r'(?<=[0-9)])\s*(?![eE][+-]?[0-9])(?=[A-Za-z(])','*',s)
    s=re.sub(r'(?<=[a-zA-Z])\s+(?=(?:sin|cos|tan|cot|sec|csc|Abs)\()', '*',s)
    return s

def expr(s,raw=False):
    if isinstance(s,S.Basic):return s
    if isinstance(s,bool) or s is None:raise ValueError('expression')
    if isinstance(s,(int,float)):return S.Rational(str(s))
    return _parse(normal(s),raw)

@lru_cache(2048)
def _parse(t,raw=False):
    if len(t)>2500:raise ValueError('size')
    node=ast.parse(t,mode='eval').body
    if sum(1 for _ in ast.walk(node))>500:raise ValueError('size')
    def build(n):
        if isinstance(n,ast.Name):
            if n.id in FUN:raise ValueError('missing argument')
            return S.pi if n.id=='pi' else symbol(n.id)
        if isinstance(n,ast.Constant):
            if isinstance(n.value,bool):return S.true if n.value else S.false
            if type(n.value) in (int,float) and len(str(n.value))<60 and math.isfinite(n.value):
                token=ast.get_source_segment(t,n)
                dec=re.search(r'[eE]([+-]?\d+)$',token)
                if dec and abs(int(dec[1]))>1000:raise ValueError('scale')
                return S.Rational(token)
        if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.USub,ast.UAdd)):
            v=build(n.operand)
            return -v if isinstance(n.op,ast.USub) else v
        if isinstance(n,ast.BinOp):
            a,b=build(n.left),build(n.right)
            if isinstance(n.op,(ast.Add,ast.Sub)):return S.Add(a,b if isinstance(n.op,ast.Add) else -b,evaluate=not raw)
            if isinstance(n.op,ast.Mult):return S.Mul(a,b,evaluate=not raw)
            if isinstance(n.op,ast.Div):return S.Mul(a,S.Pow(b,-1,evaluate=not raw),evaluate=not raw)
            if isinstance(n.op,ast.Pow):
                if n.right and isinstance(n.right,ast.BinOp) and isinstance(n.right.op,ast.Pow):raise ValueError('large power')
                if b.is_number and (b.is_real is not True or abs(b)>1000):raise ValueError('large power')
                return S.Pow(a,b,evaluate=not raw)
        if isinstance(n,ast.Compare):
            seq=[build(n.left),*map(build,n.comparators)]
            return S.And(*(CMP[type(op)](a,b) for op,a,b in zip(n.ops,seq,seq[1:])))
        if isinstance(n,ast.BoolOp):
            return (S.And if isinstance(n.op,ast.And) else S.Or)(*(build(v) for v in n.values))
        if isinstance(n,ast.Tuple) and len(n.elts)==2:return tuple(map(build,n.elts))
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in FUN and not n.keywords:
            f=FUN[n.func.id]
            if f not in (S.Piecewise,S.And,S.Or) and len(n.args)!=(2 if f in (S.Eq,S.Ne) else 1):raise ValueError('arity')
            return f(*(build(v) for v in n.args))
        raise ValueError('unsupported expression')
    r=build(node)
    if not isinstance(r,S.Expr):raise ValueError('scalar required')
    return r

def function(f):
    if isinstance(f,dict):
        pieces=f.get('tukde',f.get('pieces'))
        if pieces is not None:
            items=[]
            for p in pieces:
                val,cond=(p['likho'],p.get('jab',p.get('if',True))) if isinstance(p,dict) else p
                items.append(f'({val},{cond})')
            return 'Piecewise('+','.join(items)+')'
        return f['likho']
    return f

def same(a,b):
    if a is None or b is None:return None
    if a==b:return True
    if isinstance(a,str) or isinstance(b,str):return False
    d=S.simplify(a-b)
    if d==0 or d.is_zero is True:return True
    if d.is_zero is False or d.is_rational_function(*d.free_symbols):return False
    if not d.free_symbols:return False if d.equals(0) is False else None
    for n in (S.Rational(1,3),-2,3):
        val=d.subs({v:n for v in d.free_symbols})
        if val.is_finite and val.is_zero is False:return False
    return None

def text(v):
    if v is None:return None
    if isinstance(v,str):return v
    return S.sstr(v)

def number(v):
    if v is None or isinstance(v,str) or v.free_symbols:return None
    try:
        n=float(v.evalf(30))
        return n if math.isfinite(n) else None
    except (TypeError,ValueError,OverflowError):return None

def finite(v):
    return isinstance(v,S.Expr) and v.is_real is not False and v.is_finite is not False and not v.has(*BAD,S.Limit,S.AccumBounds,S.I)

def _condition(c,x,a,sign):
    if c in (True,False):return bool(c)
    if isinstance(c,(S.And,S.Or)):
        return (all if isinstance(c,S.And) else any)(_condition(k,x,a,sign) for k in c.args)
    if not sign:return bool(c.subs(x,a))
    # Use the first non-zero term on an open side. Never choose a branch at the centre.
    u=S.Dummy('u',positive=True)
    d=(c.lhs-c.rhs).subs(x,a+sign*u)
    lead=d.as_leading_term(u)
    if lead.is_zero:value=0
    elif lead.is_positive:value=1
    elif lead.is_negative:value=-1
    else:raise ValueError('undecided branch')
    return bool(c.func(value,0))

def branch(f,x,a,sign):
    if not f.has(S.Piecewise):return f
    if isinstance(f,S.Piecewise):
        for v,c in f.args:
            if _condition(c,x,a,sign):return branch(v,x,a,sign)
        return S.nan
    args=[branch(c,x,a,sign) for c in f.args]
    if f.func in (S.Pow,S.Mul,S.Add):return f.func(*args,evaluate=False)
    return f.func(*args)

def at(raw,x,a):
    f=branch(raw,x,a,0)
    # Inspect the un-cancelled expression so that a missing point stays missing.
    for p in f.atoms(S.Pow):
        if p.exp.is_negative and S.simplify(p.base.subs(x,a)).is_zero:return None
    v=S.simplify(f.subs(x,a))
    return v if finite(v) else None

def _numbers(raw,x,a,val,sign):
    # Parameter examples are independent numerical checks, not proofs for all parameters.
    pars=sorted((raw.free_symbols|a.free_symbols|val.free_symbols)-{x},key=str)
    sub={p:S.Rational(2*j+3,2) for j,p in enumerate(pars)}
    centre=a.subs(sub)
    target=val.subs(sub)
    if not centre.is_number or not target.is_number:return None,[]
    rows=[]
    for power in (4,9,16,32,60):
        delta=S.Rational(sign,10**power)
        point=centre+delta
        f=raw.subs(sub).subs(x,point)
        # Evaluate exact rational and trigonometric arguments before rounding.
        y=f.evalf(38,maxn=400)
        if not finite(y):continue
        err=abs((f-target).evalf(24,maxn=400))/(1+abs(target.evalf(20)))
        if not err.is_number or err.is_real is not True:continue
        rows.append({'dx':str(sign)+'e-'+str(power),'y':str(y.evalf(15)),'error':str(err.evalf(4))})
        if len(rows)>=3 and err<S.Float('1e-10') and float(rows[-2]['error'])<1e-5:return True,rows
    return (False if rows else None),rows

@lru_cache(2048)
def side(f,x,a,sign):
    """Return an exact one-sided result and independent samples of the original expression."""
    try:
        chosen=branch(f,x,a,sign)
        if chosen is S.nan:return None,()
        u=S.Dummy('u',positive=True)
        g=chosen.subs(x,a+sign*u)
        v=S.limit(g,u,0,dir='+')
        if v in (S.oo,-S.oo):
            probes=[]
            for power in (5,12,24):
                val=f.subs(x,a+S.Rational(sign,10**power))
                if not finite(val) or val.free_symbols:return None,()
                probes.append({'dx':str(sign)+'e-'+str(power),'y':str(val.evalf(12))})
            ys=[float(i['y']) for i in probes]
            if all(r*(1 if v==S.oo else -1)>0 for r in ys) and abs(ys[-1])>abs(ys[-2])>abs(ys[0]):return v,tuple(probes)
            return None,tuple(probes)
        if isinstance(v,S.AccumBounds) and v.min!=v.max:
            samples=[]
            for power in (4,9,16,24):
                y=number(f.subs(x,a+S.Rational(sign,10**power)))
                if y is not None:samples.append({'dx':str(sign)+'e-'+str(power),'y':str(y)})
            return (DNE if len({r['y'] for r in samples})>=3 else None),tuple(samples)
        v=S.simplify(v)
        if not finite(v):return None,()
        ok,ev=_numbers(f,x,a,v,sign)
        return (v if ok else None),tuple(ev)
    except (ZeroDivisionError,ValueError,TypeError,OverflowError,NotImplementedError,RecursionError,S.PolynomialError):
        return None,()

def join(l,r):
    if l is None or r is None:return None
    if l==DNE or r==DNE or l in BAD or r in BAD:return DNE
    test=same(l,r)
    if test:return l
    if test is False and not (l-r).free_symbols:return DNE
    return None

def limits(f,x,a):
    l,le=side(f,x,a,-1)
    r,re=side(f,x,a,1)
    return l,r,join(l,r),{'left':list(le),'right':list(re)}

def quotient(f,x,a):
    h=symbol('h') if x!=symbol('h') else symbol('k')
    y=at(f,x,a)
    if y is None:return h,None
    return h,(f.subs(x,a+h)-y)/h

def differential(f,x,a):
    h,q=quotient(f,x,a)
    if q is None:return None,None,DNE,{}
    return limits(q,h,S.S.Zero)

def _parts(model):
    if model.get('schema',SCHEMA)!=SCHEMA:raise ValueError('schema')
    desc=model['f']
    x=symbol(desc.get('var','x') if isinstance(desc,dict) else 'x')
    return expr(function(desc),True),x,expr(model.get('poocho',{}).get('par',0))

def chord(model,h):
    f,x,a=_parts(model)
    h=expr(h)
    if h.is_zero:raise ValueError('h nonzero')
    u,v=at(f,x,a),at(f,x,a+h)
    return None if u is None or v is None else S.simplify((v-u)/h)

def table(model,hs=None):
    f,x,a=_parts(model)
    rows=[]
    for step in (hs if hs is not None else ['-1','-1/10','-1/100','-1/1000','1/1000','1/100','1/10','1']):
        h=expr(step)
        if h.is_zero:raise ValueError('h nonzero')
        p=a+h
        rows.append(dict(h=text(h),x=text(p),y=text(at(f,x,p)),slope=text(chord(model,h))))
    return rows

def points_of_interest(f,x):
    # Candidate boundaries and real denominator zeros, never plot a bridge across them.
    roots=set()
    for p in f.atoms(S.Pow):
        if p.exp.is_negative:
            roots.update(_roots(p.base,x))
    for p in f.atoms(S.Abs,S.sign):
        roots.update(_roots(p.args[0],x))
    for p in f.atoms(S.Piecewise):
        for _,c in p.args:
            for r in c.atoms(S.core.relational.Relational):
                roots.update(_roots(r.lhs-r.rhs,x))
    return sorted(roots,key=lambda s:float(s))

def _roots(poly,x):
    if poly.free_symbols-{x} or not poly.is_polynomial(x) or S.degree(poly,x)>8:return []
    return [v for v in S.solve(poly,x) if v.is_real and number(v) is not None]

def _state(y,l,r,v):
    if v is None:return UNKNOWN
    if v==DNE:return 'pole' if l in BAD or r in BAD else ('oscillation' if DNE in (l,r) else 'jump')
    if y is None:return 'hole'
    equal=same(v,y)
    return UNKNOWN if equal is None else 'continuous' if equal else 'removable'

def analyse(model,hs=None):
    f,x,a=_parts(model)
    y=at(f,x,a)
    l,r,v,ev=limits(f,x,a)
    dl,dr,d,de=differential(f,x,a)
    where=_state(y,l,r,v)
    if where in ('hole','jump','pole','removable','oscillation'):d=DNE
    tangent=S.expand(y+d*(x-a)) if finite(d) and y is not None else None
    features={}
    for p in points_of_interest(f,x):
        kind=_state(at(f,x,p),*limits(f,x,p)[:3])
        if kind!='continuous':features[text(p)]=kind
    if where not in ('continuous',UNKNOWN):features[text(a)]=where
    def show(t):return UNKNOWN if t is None else text(t)
    return dict(schema=SCHEMA,id=model.get('id',''),point=text(a),value=text(y),left=show(l),right=show(r),
                limit=show(v),exists=None if v is None else v!=DNE,kind=where,features=features,
                derivative=show(d),left_slope=show(dl),right_slope=show(dr),tangent=text(tangent),
                table=table(model,hs),probes=ev,slope_probes=de)

def nikalo(model,ask=None):
    m={**model,'poocho':ask or model.get('poocho',{})}
    q=m['poocho']
    if q.get('kya')=='chord':return text(chord(m,q['h']))
    f,x,a=_parts(m)
    if q.get('kya')=='derivative' and 'par' not in q:
        if f.has(S.Piecewise,S.Abs,S.sign):return UNKNOWN
        return text(S.diff(f,x))
    out=analyse(m,q.get('hs'))
    return out.get({'seema':'limit','dhaal':'derivative','baaya':'left','daaya':'right','talika':'table'}.get(q.get('kya'),q.get('kya')),out)

def thread(f,x,lo,hi,n=kanoon.KITNE):
    """A BIE taar with exact formula slopes, evaluated in the interior of one branch."""
    if not lo<hi or not isinstance(n,int) or n<1:raise ValueError('window')
    y=S.lambdify(x,f,modules='math')
    dy=S.lambdify(x,S.diff(f,x),modules='math')
    knots=[]
    for j in range(n+1):
        v=lo+(hi-lo)*j/n
        row=[v,float(y(v)),float(dy(v))]
        if not all(map(math.isfinite,row)):raise ValueError('nonfinite knot')
        knots.append(row)
    return knots
