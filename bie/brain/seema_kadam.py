"""Check one claimed transformation without reading a grading key.
pehle = original mathematical expression, likho = next expression, niyam = claimed
operation. par gives the approach point. Algebraic cancellation retains exclusions.
"""
from __future__ import annotations
import re
import ast
import sympy as S
from . import kadam
from .saancha import seema as M

def _out(i,eq,rule,valid,why,**more):
    if False in (eq,rule,valid):
        status='galat'
    elif None in (eq,rule,valid):
        status=M.UNKNOWN
    else:status='sahi'
    return dict(kadam=i,barabar=eq,niyam_mila=rule,lag_sakta=valid,status=status,
                why=f'Kadam {i} · '+why,**more)

def _operator(t):
    top=ast.parse(M.normal(t),mode='eval').body
    return type(top.op) if isinstance(top,ast.BinOp) else None

def _sandwich(lo,f,hi,x,a):
    L=M.limits(lo,x,a)[2]
    H=M.limits(hi,x,a)[2]
    if L==M.DNE or H==M.DNE or M.same(L,H) is False:return False
    if L is None or H is None:return None
    # Known unit-circle bound, or a certified polynomial / bounded oscillation.
    for wave in f.atoms(S.sin):
        arg=wave.args[0]
        if x not in arg.free_symbols or not M.same(f,wave/arg):continue
        if not M.same(M.limits(arg,x,a)[2],S.S.Zero):continue
        if M.same(lo,S.cos(arg)) and M.same(hi,S.S.One):return True
        if M.same(lo,S.S.One) and M.same(hi,S.cos(arg)):return False
    def nonneg(d):
        d=S.factor(d)
        if d.is_nonnegative:return True
        if d.is_negative:return False
        # An affine expression in one bounded trig term attains its minimum
        # on [-1,1] at one of the two ends. Prove both inequalities there.
        waves=d.atoms(S.sin,S.cos)
        if len(waves)==1:
            w=next(iter(waves))
            z=S.Dummy(real=True)
            linear=d.xreplace({w:z})
            if linear.is_polynomial(z) and S.degree(linear,z)<=1:
                if all(S.simplify(linear.subs(z,k)).is_nonnegative for k in (-1,1)):return True
        for s in (-1,1):
            u=S.Dummy(positive=True)
            z=d.subs(x,a+s*u)
            if z.is_nonnegative:continue
            if z.is_rational_function(u):
                if z.as_leading_term(u).is_positive:continue
                if z.as_leading_term(u).is_negative:return False
            for step in (S.Rational(1,10**8),S.Rational(1,10**13)):
                if z.subs(u,step).is_negative:return None
            return None
        return True
    pair=(nonneg(f-lo),nonneg(hi-f))
    if False in pair:return False
    return True if all(pair) else None

def _domain_lost(f,to,x,a):
    # A newly introduced hole at a regular point breaks identity. Removing a
    # factor is legal only on the inherited domain, never as a value at that hole.
    for p in M.points_of_interest(to,x):
        if M.at(f,x,p) is not None and M.at(to,x,p) is None:return True
    return False

def _check(q,i):
    before=M.function(q['pehle'])
    after=str(q['likho']).strip()
    k=str(q.get('niyam','')).strip().lower().replace(' ','_')
    k={'limit':'both','left_limit':'left','right_limit':'right','rationalise':'rationalize',
       'quotient_rule':'quotient','power_rule':'power','product_rule':'product',
       'cancel_h':'h_se_baato','sandwich_theorem':'sandwich','substitution':'substitute',
       'theorem_2':'theorem2','simplification':'simplify','dhaal':'derivative_at'}.get(k,k)
    if k=='arithmetic':
        line=str(before)+' = '+after
        result=kadam.check(line)
        if result:
            if result[0].get('minor'):return _out(i,None,True,True,'Precision ya rounding check karo.')
            return _out(i,False,True,True,'Hisaab dono taraf alag hai.',finding=result[0]['kind'])
        f=M.expr(before)
        if f.free_symbols or M.expr(after).free_symbols:return _out(i,None,None,None,'Is hisaab mein variable hai.')
        if not M.finite(f):return _out(i,None,True,False,'Yahaan bhaag defined nahi hai.')
        # A silent arithmetic reader can also mean that it could not read the input.
        if not M.same(f,M.expr(after)):return _out(i,None,True,True,'Hisaab ki jaanch adhuri hai.')
        return _out(i,True,True,True,'Hisaab mila.')
    x=M.symbol(q.get('var','h' if k in ('h_se_baato','h_ko_0') else 'x'))
    a=M.expr(q.get('par',0))
    raw=M.expr(before,True)
    f=M.expr(before)
    op=_operator(before)
    if not M.finite(f) and not f.has(S.Piecewise):
        return _out(i,None,None,False,'Pichhli expression hi defined nahi hai.')
    if re.search(r'(?<![\d.])0\s*/\s*0(?![\d.])',M.normal(after)):
        return _out(i,False,k=='substitute',False,'0/0 se koi value tay nahi hoti.')
    target=M.DNE if after.upper() in ('DNE','DOES NOT EXIST','NAHI HAI','UNDEFINED') else M.expr(after)
    if target!=M.DNE and not M.finite(target):return _out(i,False,None,False,'Daayi taraf value defined nahi hai.')
    rule=None
    valid=None
    expected=None
    hint='Niyam ka saboot poora nahi mila.'
    restrictions=[]
    if k in ('cancel','h_se_baato','expand','factor','simplify','rationalize','identity'):
        expected=f
        post=M.expr(after,True)
        valid=not _domain_lost(raw,post,x,a)
        if raw.has(S.Pow):
            for power in sorted(raw.atoms(S.Pow),key=str):
                if power.exp.is_negative and power.base.free_symbols:
                    restrictions.append(str(power.base)+' != 0')
        if k in ('cancel','h_se_baato'):
            top,bot=S.fraction(raw,exact=True)
            bot2=S.fraction(post,exact=True)[1]
            common=S.gcd(S.expand(top),S.expand(bot))
            rule=bool(bot!=1 and common!=1 and S.simplify(bot/bot2)!=1)
            if k=='h_se_baato':
                rule=rule and bool(S.simplify(bot).subs(x,0)==0)
                if q.get('h') is not None and M.expr(q['h'])==0:valid=False
            if str(bot)+' != 0' not in restrictions:restrictions.append(str(bot)+' != 0')
            hint='Sirf common nonzero factor kaat sakte hain.'
        elif k=='expand':
            rule=bool((S.expand(f)!=f or raw!=f) and S.expand(target)==target)
            hint='Har term ko multiply karo.'
        elif k=='factor':
            rule=bool(post.is_Mul or post.is_Pow)
            hint='Factors ko phir se multiply karke dekho.'
        elif k=='rationalize':
            def radical(z):
                return any(p.exp.is_Rational and p.exp.q>1 for p in z.atoms(S.Pow))
            # A conjugate may clear a radical in either member of a fraction.
            before_parts=raw.as_numer_denom()
            after_parts=post.as_numer_denom()
            rule=any(radical(old) and not radical(S.expand(new)) for old,new in zip(before_parts,after_parts))
            if not rule and any(map(radical,before_parts)) and raw!=post:rule=None
            hint='Conjugate se numerator ya denominator ka root hatna chahiye.'
        else:
            rule=True
            hint='Pehle aur ab ke expressions barabar nahi hain.'
    elif k=='chord':
        h,expected=M.quotient(raw,x,a)
        valid=expected is not None and (q.get('h') is None or M.expr(q['h'])!=0)
        rule=True
        if q.get('h') is not None and M.at(raw,x,a+M.expr(q['h'])) is None:valid=False
        restrictions.append(str(h)+' != 0')
        hint='Change in value ko usi interval ke change in input se baanto.'
    elif k in ('both','left','right','h_ko_0','substitute','theorem2','trig_limit','sandwich') or k.startswith('theorem1'):
        l,r,overall,_=M.limits(raw,x,a)
        expected={'left':l,'right':r}.get(k,overall)
        rule=True
        valid=True
        hint='Dono taraf alag se paas jaakar dekho.'
        if k=='substitute':
            y=M.at(raw,x,a)
            valid=False if y is None else M.same(y,overall)
            hint='Is point par seedhi substitution valid nahi hai.' if valid is False else 'Point ki value dobara nikaalo.'
        elif k=='h_ko_0':
            rule=a==0
            if q.get('h') is not None and M.expr(q['h'])==0:valid=False
            hint='Interval ko zero ke paas le jaate hain.'
        elif k.startswith('theorem1'):
            ops={ast.Add:'sum',ast.Sub:'difference',ast.Mult:'product',ast.Div:'quotient'}
            rule=op in ops and k in ('theorem1','theorem1_'+ops.get(op,''))
            if rule:
                node=ast.parse(M.normal(before),mode='eval').body
                left,right=[M.limits(M.expr(ast.unparse(t),True),x,a)[2] for t in (node.left,node.right)]
                valid=False if M.DNE in (left,right) or op==ast.Div and right==0 else None if None in (left,right) else True
                if op==ast.Div and valid and right.free_symbols and right.is_zero is None:valid=None
            hint='Alag limits honi chahiye. Bhaag mein neeche ki limit zero nahi ho sakti.'
        elif k=='theorem2':
            top,bot=S.fraction(raw,exact=True)
            n=S.degree(top,x) if top.is_polynomial(x) else None
            rule=bool(n and n>0 and M.same(bot,x-a) and M.same(top,x**n-a**n)) if n is not None else None
            valid=True if rule else None
            hint='Power difference aur neeche ke factor ka point ek hi hona chahiye.'
        elif k=='trig_limit':
            rule=bool(raw.has(S.sin,S.cos,S.tan,S.csc,S.cot,S.sec))
            valid=q.get('unit','rad').lower() in ('radian','radians','rad')
            hint='Angle radians mein lo aur argument ka factor dekho.'
        elif k=='sandwich':
            valid=_sandwich(M.expr(q['neeche']),f,M.expr(q['upar']),x,a)
            hint='Lower aur upper bounds ka order aur unki common limit jaancho.'
    elif k in ('power','constant','derivative','product','quotient','sum','trig','derivative_at','first_principles'):
        at_point='par' in q and (k=='derivative_at' or q.get('at_point',False) or (target==M.DNE or x not in target.free_symbols))

        rule={'power':op==ast.Pow and raw.is_Pow and raw.base==x and not raw.exp.has(x),
              'constant':not f.has(x),'product':op==ast.Mult,'quotient':op==ast.Div,
              'sum':op in (ast.Add,ast.Sub),'trig':bool(raw.has(S.sin,S.cos,S.tan,S.sec,S.cot,S.csc))}.get(k,True)
        valid=True
        hint={'product':'Product mein dono factors ki baari aati hai.',
              'quotient':'Numerator ka order aur denominator ki power dekho.',
              'derivative_at':'Left aur right chord ki dhaal milni chahiye.',
              'power':'Power ki coefficient aur nayi power jaancho.'}.get(k,'Derivative ka sign aur terms jaancho.')
        if k=='product' and raw.is_Pow and raw.exp.is_Integer and raw.exp>1:
            # A positive power can also be multiplied out into factors.
            rule=None
        if k=='first_principles':
            rule=None
            if 'chord' in q:
                centre=a if at_point else x
                rule=M.same(M.quotient(raw,x,centre)[1],M.expr(q['chord']))
        if at_point or k=='derivative_at':
            expected=M.differential(raw,x,a)[2]
            if k!='derivative_at' and (M.at(raw,x,a) is None or expected==M.DNE):valid=False
            if k in ('product','quotient','sum') and rule:
                node=ast.parse(M.normal(before),mode='eval').body
                for part in (node.left,node.right):
                    v=M.differential(M.expr(ast.unparse(part),True),x,a)[2]
                    if v==M.DNE:valid=False
                    elif v is None and valid:valid=None
        elif raw.has(S.Abs,S.Piecewise):valid=None
        else:
            expected=S.diff(f,x)
            if target!=M.DNE and _domain_lost(raw,M.expr(after,True),x,a):valid=False
            if k=='quotient':
                denominator=S.fraction(raw,exact=True)[1]
                restrictions.append(str(denominator)+' != 0')
                if denominator==0:valid=False
    eq=M.same(expected,target)
    if rule is False:hint='Likha hua niyam is expression ki banawat se nahi milta.'
    elif valid is False and eq is True and k not in ('substitute','sandwich','trig_limit') and not k.startswith('theorem1'):
        hint='Nateeja milne par bhi niyam ki shart poori nahi hoti.'
    elif eq is True and rule is True and valid is True:hint='Kadam aur niyam mile.'
    elif False not in (eq,rule,valid) and None in (eq,rule,valid):hint='Is kadam ka poora saboot nahi mila.'
    return _out(i,eq,rule,valid,hint,shart=restrictions)

def check(step,i=1):
    try:return _check(step,i)
    except (ValueError,TypeError,AttributeError,SyntaxError,OverflowError,NotImplementedError,RecursionError,KeyError,ZeroDivisionError,S.PolynomialError):
        return _out(i,None,None,None,'Pata nahi. Expression ya niyam ko aur saaf likho.')

def jaanch(model):
    """A model can omit pehle. It is always inherited from the previous line."""
    if isinstance(model,list):return [check(q,j) for j,q in enumerate(model,1)]
    f=model['f']
    previous=M.function(f)
    rows=[]
    var=f.get('var','x') if isinstance(f,dict) else 'x'
    point=model.get('poocho',{}).get('par',0)
    # Cancelling a factor changes the written formula but does not fill its hole.
    excluded=set()
    for i,q in enumerate(model['kadam'],1):
        if 'pehle' in q and str(q['pehle'])!=str(previous):
            try:ok=M.same(M.expr(q['pehle']),M.expr(previous))
            except Exception:ok=None
            if not ok:
                rows.append(_out(i,ok,None,None,'Yeh line pichhli line se nahi nikli.'))
                break
        step=dict(q,pehle=previous,var=var)
        if 'par' in model.get('poocho',{}) or var=='h':step.setdefault('par',point)
        k=str(q.get('niyam','')).lower()
        if k in ('substitute','substitution') and (var,M.text(M.expr(step.get('par',0)))) in excluded:
            rows.append(_out(i,None,True,False,'Pehle ka denominator is point par zero tha. Sirf paas ki values lo.'))
            break
        rows.append(check(step,i))
        if rows[-1]['status']!='sahi':break
        if k in ('cancel','h_se_baato','cancel_h','simplify','simplification','rationalize','rationalise','identity','factor','expand'):
            prev=M.expr(previous,True)
            t=M.symbol(var)
            for z in M.points_of_interest(prev,t):
                if M.at(prev,t,z) is None:excluded.add((var,M.text(z)))
        elif k=='chord':
            var,point='h',0
            excluded={(var,'0')}
        else:excluded.clear()
        previous=q['likho']
    return rows

JUDA=re.compile(r'/\s*(\d+(?:\.\d+)?)([a-zA-Zθ])(?![a-zA-Z(])')      # "/3x", written without brackets

def line(s,niyam=None):
    """Short written equations, including plain d/dx, lim x→a and arithmetic. "sin 3x/3x" can be read in two ways:
    the one in which the line holds is meant, and it is wrong only when it is wrong in both (never blame a right step)."""
    s=s.strip()
    if JUDA.search(s):
        ways=[_line(JUDA.sub(r'/(\1*\2)',s),niyam),_line(s,niyam)]
        return next((r for r in ways if r['status']=='sahi'),next((r for r in ways if r['status']==M.UNKNOWN),ways[0]))
    return _line(s,niyam)

def _line(s,niyam=None):
    if '=' not in s:return _out(1,None,None,None,'Equals sign chahiye.')
    left,right=map(str.strip,s.split('=',1))
    d=re.match(r'd/d([a-z])\s*(.+)',left)
    lim=re.match(r'lim\s*([a-z])\s*(?:→|->)\s*([+-]?(?:[\d.]+|π|pi)(?:/\d+)?)\s+(.+)',left)
    if d:return check(dict(pehle=d[2],likho=right,var=d[1],niyam=niyam or 'derivative'))
    if lim:return check(dict(pehle=lim[3],likho=right,var=lim[1],par=lim[2],niyam=niyam or 'both'))
    try:
        symbols=M.expr(left).free_symbols
        if symbols:return check(dict(pehle=left,likho=right,var=str(next(iter(symbols))),niyam=niyam or 'simplify'))
    except Exception:pass
    numeric=re.sub(r'\s+(?:m/s|s|m)$','',right)
    return check(dict(pehle=left,likho=numeric,niyam=niyam or 'arithmetic'))
