"""Batch evaluation of expression data. No answer file or dependency on question numbers."""
from __future__ import annotations
from pathlib import Path
import json
import sympy as S
from .saancha import seema as M

x=M.symbol('x')
def require(v):
    if v is None:raise ValueError('undecided')
    return M.text(v)

def _limits(args):
    f,p,*var=args
    t=M.symbol(var[0]) if var else x
    a=M.expr(p)
    l,r,v,checks=M.limits(M.expr(f,True),t,a)
    return dict(at=M.text(a),left=require(l),right=require(r),answer=require(v),evidence=checks)

def _derive(f,x):
    # Preserve the value at a zero of the base when a symbolic integer
    # exponent is positive. Avoid rewriting b^(n-1) as b^n / b.
    if f.is_Pow and f.exp.free_symbols and x not in f.exp.free_symbols:
        return f.exp*f.base**(f.exp-1)*S.diff(f.base,x)
    if f.is_Add:return S.Add(*(_derive(v,x) for v in f.args))
    if f.is_Mul and any(p.exp.free_symbols for p in f.atoms(S.Pow)):
        parts=list(f.args)
        return S.Add(*(_derive(v,x)*S.Mul(*(parts[:j]+parts[j+1:])) for j,v in enumerate(parts)))
    return S.diff(f,x)

def _derivative(s,first=False):
    f=M.expr(s)
    rule=_derive(f,x)
    result={'method':'derivative','original_domain':str(s)}
    if first:
        h=M.symbol('h')
        q=(f.subs(x,x+h)-f)/h
        l,r,d,ev=M.limits(q,h,S.S.Zero)
        if d is None or d==M.DNE or M.same(rule,d)!=True:raise ValueError('difference quotient')
        result.update(method='difference quotient',h_nonzero=M.text(q),
                      left=M.text(l),right=M.text(r),evidence=ev)
        rule=d
    # A trigonometric simplification may introduce spurious singularities.
    # Keep a derivative valid everywhere on the original differentiable domain.
    if rule.is_rational_function(x) and not (rule.free_symbols-{x}):rule=S.factor(rule)
    if not M.finite(rule):raise ValueError('derivative')
    result['answer']=M.text(rule)
    if any(p.exp.free_symbols for p in f.atoms(S.Pow)):
        result['exponent_note']='For a zero exponent, remove the constant factor before evaluating. Keep exclusions of the original expression.'
    return result

def _formula(q):
    if 'limit' in q:return [_limits(t) for t in q['limit']]
    if 'd1' in q:return [_derivative(s,True) for s in q['d1']]
    if 'series_at' in q or 'd_at' in q:
        if 'series_at' in q:
            lo,hi,formula,*places=q['series_at']
            term=M.expr(formula)
            f=S.Add(*(term.subs(M.symbol('i'),k) for k in range(lo,hi+1)))+q.get('constant',0)
        else:
            source,*places=q['d_at']
            f=M.expr(source,True)
        values=[]
        out=[]
        for p in places:
            a=M.expr(p)
            if 'series_at' in q:
                d=S.diff(f,x).subs(x,a)
                row=dict(at=str(p),answer=require(d),method='finite sum of powers')
            else:
                l,r,d,ev=M.differential(f,x,a)
                row=dict(at=str(p),answer=require(d),method='two slopes',left=require(l),right=require(r),evidence=ev)
            out.append(row)
            values.append(d)
        if 'prove' in q:
            eq=M.expr(q['prove']).subs({M.symbol('v'+str(i)):v for i,v in enumerate(values)})
            out.append(dict(relation=q['prove']+' = 0',difference=M.text(eq),answer=str(M.same(eq,S.S.Zero))))
        return out
    if 'series' in q:
        term,lo,hi=q['series']
        index=M.symbol('i')
        d=_derive(M.expr(term),x)
        upper=M.expr(hi)
        if d.subs(index,upper)==0:upper-=1
        return [dict(answer=M.text(S.Sum(d,(index,lo,upper))),method='termwise derivative, finite sum')]
    if 'match' in q:
        f=M.expr(q['match'],True)
        eqs,edges=[],[]
        for n in q['at']:
            p=M.expr(n)
            l,r,_,ev=M.limits(f,x,p)
            edges.append(dict(at=n,left=require(l),right=require(r),evidence=ev))
            eqs.append(l-r)
            if q.get('equal_value'):eqs.append(l-M.at(f,x,p))
        syms=[M.symbol(v) for v in q['solve']]
        solved=S.solve(eqs,syms,dict=True)
        return [dict(conditions=[M.text(S.expand(t))+' = 0' for t in eqs],sides=edges,
                answer=[{str(k):M.text(v) for k,v in s.items()} for s in solved],
                free=[str(y) for y in syms if all(y not in s for s in solved)])]
    if 'where' in q:
        f=M.expr(q['where'],True)
        if not all(val.is_polynomial(x) or val.replace(S.Abs,lambda u:u).is_polynomial(x) for val,_ in f.args):
            raise ValueError('unknown interior')
        removed=[];cuts=[]
        for a in M.points_of_interest(f,x):
            l,r,v,ev=M.limits(f,x,a)
            if v==M.DNE:removed.append(a)
            cuts.append(dict(at=str(a),left=require(l),right=require(r),answer=require(v),evidence=ev))
        return [dict(answer=M.text(S.S.Reals-S.FiniteSet(*removed)),boundaries=cuts,method='continuous on each open piece')]
    if 'known_ratio' in q:
        r=q['known_ratio']
        g=_limits([r['den'],r['at']])
        return [dict(answer=M.text(M.expr(r['offset'])+M.expr(g['answer'])*M.expr(r['value'])),
                     multiplier=g,method='finite product plus constant, off the point')]
    if 'finite_product' in q:
        src,first,other=q['finite_product']
        y=M.expr(src)
        root=y.subs(M.symbol('a_i'),M.expr(first))
        zero=_limits([str(root),first])
        if zero['answer']!='0':raise ValueError('no zero factor')
        return [dict(at=first,answer=zero['answer'],factor=zero,method='one zero factor, others finite'),
                dict(at=other,answer=M.text(S.Product(y.subs({x:M.expr(other),M.symbol('a_i'):S.IndexedBase('a')[M.symbol('i')]}),(M.symbol('i'),1,M.symbol('n')))),
                     method='finite product of continuous factors',index='a_i denotes the ith constant')]
    raise ValueError('unsupported query')

def solve(q,mode='d'):
    if isinstance(q,dict):return _formula(q)
    if mode=='limit':return [_limits(q)]
    return [_derivative(f) for f in (q if isinstance(q,list) else [q])]

def evaluate(path):
    """`path`: a file of questions as expressions, or what it holds: {"sections": [{"name", "type", "items": [[page, question]]}]}."""
    data=path if isinstance(path,dict) else json.loads(Path(path).read_text(encoding='utf-8'))
    rows=[]
    for section in data['sections']:
        for i,(page,q,*cond) in enumerate(section['items'],1):
            row={'id':section['name']+'.'+str(i),'printed_page':page,'input':q}
            if cond or section.get('assume'):row['assuming']=' '.join([section.get('assume',''),*cond]).strip()
            try:
                parts=solve(q,section['type'])
                row.update(status='computed',answer=[p['answer'] for p in parts],parts=parts)
            except (ArithmeticError,TypeError,ValueError,NotImplementedError,S.PolynomialError,RecursionError) as err:
                row.update(status=M.UNKNOWN,answer=M.UNKNOWN,note=str(err))
            rows.append(row)
    return rows

if __name__=='__main__':
    import sys
    print(json.dumps(evaluate(sys.argv[1]),ensure_ascii=False,indent=1))
