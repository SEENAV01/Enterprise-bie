"""Limits and derivatives (bie/brain/saancha/seema.py, seema_kadam.py, seema_prashn.py, seema_demo.py; Astra's Kaam 43). No book's answers stand here.
It needs SymPy, which is an extra of the toolbox (pyproject, toolbox-core): so it lies here and runs in the toolbox lane, which fails on any skip; the canonical gates do not install it."""
import ast
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch

import sympy as S

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from bie.brain import kadam, vastu, seema_kadam as K, seema_demo as D, seema_prashn as Q
from bie.brain.saancha import seema as M

LOCK='f57e8292908889db54d6bf13996a5aa7581f6cf0cbd6e6961e80c2a44382340f'
def load(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))

def model(f,a=0,var='x'):
    return dict(schema=M.SCHEMA,f=dict(likho=f,var=var) if isinstance(f,str) else f,poocho=dict(kya='dhaal',par=a))

def ask(f,a=0):
    return M.analyse(model(f,a),[])

class Formula(unittest.TestCase):
    def test_both_sides(self):
        r=ask(dict(tukde=[{'likho':'x+2','jab':'x<1'},['5-x',True]]),1)
        self.assertEqual([r[k] for k in ['left','right','value','kind','limit','exists']],['3','4','4','jump','DNE',False])
        self.assertEqual(r['features'],{'1':'jump'})
        for name,sign in [('left',-1),('right',1)]:
            ev=r['probes'][name]
            self.assertGreaterEqual(len(ev),3)
            self.assertTrue(all(float(q['dx'])*sign>0 for q in ev))
            self.assertLess(abs(float(ev[-1]['y'])-float(r[name])),1e-8)

    def test_probe_veto(self):
        M.side.cache_clear()
        try:
            with patch.object(M.S,'limit',return_value=S.Integer(7)):
                v,ev=M.side(M.expr('x+4'),M.symbol('x'),S.S.Zero,-1)
                self.assertIsNone(v)
                self.assertGreaterEqual(len(ev),3)
        finally:M.side.cache_clear()

    def test_holes(self):
        for f,a,y in [('x/x',0,'1'),('(x²−25)/(x−5)',5,'10'),('sin(x)/x',0,'1'),('(sqrt(1+x)-1)/x',0,'1/2')]:
            s=ask(f,a)
            self.assertEqual((s['kind'],s['value'],s['limit'],s['derivative'],s['tangent']),('hole',None,y,M.DNE,None))
        self.assertEqual(ask('(x**2-9)/(x-3)')['features'],{'3':'hole'})

    def test_different_dot(self):
        r=ask('Piecewise((x**2,x!=2),(7,True))',2)
        self.assertEqual((r['value'],r['limit'],r['derivative'],r['kind']),('7','4','DNE','removable'))

    def test_corner_and_smooth_join(self):
        s=ask('|x-3|',3)
        self.assertEqual((s['limit'],s['left_slope'],s['right_slope'],s['derivative']),('0','-1','1','DNE'))
        self.assertEqual(ask('Piecewise((x*x,x<=0),(-x*x,True))')['derivative'],'0')
        self.assertEqual(ask('Piecewise((3*x+1,x<2),(x**2+3,True))',2)['derivative'],'DNE')

    def test_split_nested_and_pole(self):
        s=ask('Piecewise(((x**2-1)/(x-1),x<=1),(x+1,True))',1)
        self.assertEqual((s['kind'],s['limit']),('hole','2'))
        self.assertEqual(ask('1/(x-2)',2)['kind'],'pole')
        self.assertEqual(ask('x/Abs(x)',5)['features'],{'0':'jump'})
        self.assertEqual(ask('sin(1/x)')['kind'],'oscillation')

    def test_nonzero_chords_and_tangent(self):
        m=model('4.9*t**2',2,'t')
        s=M.analyse(m,['-1','1/2'])
        self.assertEqual(s['derivative'],'98/5')
        self.assertEqual([q['slope'] for q in s['table']],['147/10','441/20'])
        self.assertEqual(S.expand(M.expr(s['tangent'])-M.expr('98*t/5-98/5')),0)
        for h in [-1,'1/8','-1/37','1/1999']:
            self.assertEqual(M.chord(m,h),M.expr('98/5')+M.expr(h)*S.Rational(49,10))
        with self.assertRaises(ValueError):M.chord(m,0)
        self.assertIsNone(M.chord(model('1/x',1),-1))
        self.assertEqual(M.nikalo(m),'98/5')

    def test_trig_and_root(self):
        for f,v in [('sin(7*x)/sin(4*x)','7/4'),('(1-cos(2*x))/x**2','2'),('tan(3*x)/x','3')]:
            self.assertEqual(ask(f)['limit'],v)
        self.assertEqual(ask('sqrt(x+4)')['derivative'],'1/4')
        self.assertEqual(ask('sqrt(x)')['left'],M.UNKNOWN)

    def test_input(self):
        for f in ["__import__('os')",'(2).__class__','lambda t:t','x**(2**15)','foo(x)','x[0]']:
            with self.assertRaises((SyntaxError,TypeError,ValueError)):M.expr(f)
        for a,b in [('1e-7','1/10000000'),('sin² x','sin(x)**2'),('sin 2x','sin(2*x)'),('2x(x+1)','2*x*(x+1)'),('√(1+x)','sqrt(1+x)')]:
            self.assertEqual(M.expr(a),M.expr(b))

class Steps(unittest.TestCase):
    def test_sealed_questions(self):
        path=ROOT/'tests/fixtures/seema/kadam_60.json'
        self.assertEqual(sha256(path.read_bytes()).hexdigest(),LOCK)
        items=load('tests/fixtures/seema/kadam_60.json')
        self.assertEqual(Counter(x['sahi'] for x in items),{True:30,False:30})
        blind=[{k:v for k,v in q.items() if k not in ('sahi','id')} for q in items]
        results=K.jaanch(blind)
        for q,r in zip(items,results,strict=True):
            self.assertEqual(r['kadam'],q['id'])
            self.assertEqual(r['status'],'sahi' if q['sahi'] else 'galat',q['id'])

    def test_what_a_child_writes_without_brackets_is_not_blamed(self):
        """Claude's own 34 lines, 2 January 2027: "sin 3x/3x = 1" was read as (sin 3x / 3) x, and a right step was called wrong."""
        for s,want in [('lim x→0 sin 3x/3x = 1','sahi'),('lim x→0 sin 3x/3x = 3','galat'),('d/dx 1/2x = −1/(2x²)','sahi'),('(6x² )/2x = 3x','sahi'),('lim x→π/2 (x − 1) = π/2 − 1','sahi'),('lim x→π (x − 3) = 0','galat')]:
            self.assertEqual(K.line(s)['status'],want,s)

    def test_questions_as_data(self):
        rows=Q.evaluate({'sections':[{'name':'apna','type':'limit','items':[[1,['(x**2-49)/(x-7)',7]],[1,['Abs(x-2)/(x-2)',2]]]},{'name':'dhaal','type':'d','items':[[1,'x**2*sin(x)'],[1,'foo(x)']]}]})
        self.assertEqual([r['answer'] for r in rows],[['14'],['DNE'],['x**2*cos(x) + 2*x*sin(x)'],'pata nahi'])

    def test_original_text(self):
        lines=[("(19.6 − 4.9) ÷ (2 − 1) = 14.7 m/s",True),("(19.6 − 4.9) ÷ (2 − 1) = 15.7 m/s",False),("((2 + h)² − 4)/h = 4 + h",True),("((2 + h)² − 4)/h = 4 + 2h",False),
               ("(x² − 4)/(x − 2) = x + 2",True),("(x² − 4)/(x − 2) = x − 2",False),("lim x→2 (x² − 4)/(x − 2) = 0/0 = 0",False),("d/dx (x² sin x) = 2x cos x",False)]
        self.assertEqual(len(lines),8)
        for line,true in lines:
            self.assertEqual(K.line(line)['status'],'sahi' if true else 'galat',line)

    def test_delegate_arithmetic(self):
        with patch.object(kadam,'check',wraps=kadam.check) as old:
            self.assertEqual(K.line('3 + 2 = 5')['status'],'sahi')
            old.assert_called_once()

    def test_wrong_reason_right_answer(self):
        for f,t,n in [('sin(x)/x','1','theorem1_quotient'),('h/h','1','substitute')]:
            s=K.check(dict(pehle=f,likho=t,niyam=n,var='h' if 'h' in f else 'x',par=0))
            self.assertEqual((s['barabar'],s['lag_sakta'],s['status']),(True,False,'galat'))
        r=K.check(dict(pehle='x**3+cos(x)',likho='3*x**2-sin(x)',niyam='product'))
        self.assertEqual((r['barabar'],r['niyam_mila']),(True,False))

    def test_other_rules(self):
        for q in [dict(pehle='sin(2*x)/(2*x)',neeche='cos(2*x)',upar='1',niyam='sandwich',likho='1'),
                  dict(pehle='(sqrt(x+1)-1)/x',likho='1/(1+sqrt(x+1))',niyam='rationalize'),
                  dict(pehle='(x**6-1)/(x-1)',par=1,likho='6',niyam='theorem2'),
                  dict(pehle='(x+2)*sin(x)',likho='sin(x)+(x+2)*cos(x)',niyam='product')]:
            self.assertEqual(K.check(q)['status'],'sahi',q)
        for q in [dict(pehle='(h**2+h)/h',likho='h+1',niyam='h_se_baato',h=0),
                  dict(pehle='x',likho='x**2/x',niyam='simplify'),
                  dict(pehle='1/x',likho='(1/(1+h)-1)/h',par=1,h=-1,niyam='chord')]:
            self.assertEqual(K.check(q)['status'],'galat',q)

    def test_unknown(self):
        self.assertEqual(K.check(dict(pehle='x**2',likho='2*x',niyam='made_up'))['status'],M.UNKNOWN)
        self.assertEqual(K.line('no clear equation')['status'],M.UNKNOWN)

    def test_cancellation_keeps_the_hole(self):
        m=model('(x**2-16)/(x-4)',4)
        m['kadam']=[dict(niyam='cancel',likho='x+4'),dict(niyam='substitute',likho='8')]
        self.assertEqual([s['status'] for s in K.jaanch(m)],['sahi','galat'])
        m['kadam'][1]['niyam']='both'
        self.assertEqual([s['status'] for s in K.jaanch(m)],['sahi','sahi'])

    def test_sequence(self):
        m=model('x**2',3)
        m['kadam']=[dict(niyam='chord',likho='((3+h)**2-9)/h'),dict(niyam='h_se_baato',likho='6+h'),dict(niyam='h_ko_0',likho='6')]
        self.assertEqual([s['status'] for s in K.jaanch(m)],['sahi']*3)
        m['kadam'][1]['pehle']='(5*h+h**2)/h'
        self.assertEqual(K.jaanch(m)[-1]['kadam'],2)
        self.assertEqual(K.jaanch(m)[-1]['status'],'galat')

class Batch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=Q.evaluate(ROOT/'tests/fixtures/seema/sawaal.json')

    def test_all_inputs(self):
        self.assertEqual(Counter(r['id'].rsplit('.',1)[0] for r in self.rows),{'limit':7,'mila':7,'dhaal':5})
        self.assertEqual([x['id'] for x in self.rows if x['status']!='computed'],[])
        for x in self.rows:
            for p in x['parts']:
                for record in [p,*p.get('sides',[]),*p.get('boundaries',[])]:
                    if 'left' in record:
                        self.assertTrue(all(len(record['evidence'][key])>=3 for key in ('left','right')))

    def test_derivative_sample_crosscheck(self):
        # Independent finite differences at interior points, not official grading.
        tested=0
        for q in self.rows:
            for p in q['parts']:
                if 'original_domain' not in p:continue
                f,g=M.expr(p['original_domain']),M.expr(p['answer'])
                params={sym:S.Integer(4) if str(sym) in ('n','m') else S.Rational(5+i,3) for i,sym in enumerate(sorted((f.free_symbols|g.free_symbols)-{Q.x},key=str))}
                f,g=f.subs(params),g.subs(params)
                for a in [S.Rational(7,10),S.Rational(13,10)]:
                    h=S.Rational(1,10**12)
                    z=(f.subs(Q.x,a+h)-f.subs(Q.x,a-h))/(2*h)
                    claim=g.subs(Q.x,a)
                    relative=float(abs((z-claim).evalf(32)))/(1+abs(float(claim.evalf(32))))
                    self.assertLess(relative,1e-11,q['id'])
                    tested+=1
        self.assertGreaterEqual(tested,16)

class Player(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.pack=D.film()

    def test_shared_cards(self):
        self.assertTrue(self.pack['vastu'])
        for name,card in self.pack['vastu'].items():
            # cards_of removes authoring metadata for the player. Validate the source, then its export.
            source=vastu.cards()[name]
            self.assertEqual(vastu.card_problems(source),[])
            self.assertEqual(source['banao'],card['banao'])
        for shot in self.pack['shots']:
            self.assertTrue(all(p['card'] in self.pack['vastu'] for p in shot['vastu']))

    def test_variant_counts(self):
        for v in self.pack['explore'][:5]:
            self.assertEqual(len(set(row['label'] for row in v['data'])),10)
        for row in self.pack['explore'][3]['data']:
            h=.17
            w,z,dx,dy=[row[k] for k in ('u','v','du','dv')]
            self.assertAlmostEqual((w+h*dx)*(z+h*dy)-w*z,row['slope']*h+dx*dy*h*h)
        for v in self.pack['explore'][4]['data']:
            for theta in [.02,.35,.89]:
                self.assertLess(math.sin(theta),theta)
                self.assertLess(theta,math.tan(theta))

    def test_drawn_slopes(self):
        for row in self.pack['explore'][0]['data']:
            f=S.lambdify(Q.x,M.expr(row['source']),modules='math')
            for sign,col in ((-1,'left'),(1,'right')):
                curve=vastu.taar(row[col])
                for j in range(301):
                    h=sign*.91*row['r']*.003**(j/300)
                    t=row['a']+h
                    self.assertLess(abs(curve(t)-f(t))/abs(h),1e-6)

    def test_story_model(self):
        for story in self.pack['explore'][5:]:
            self.assertEqual([r['status'] for r in K.jaanch(story['model'])],['sahi']*3)
            self.assertAlmostEqual(float(M.expr(M.nikalo(story['model']))),story['data'][0]['slope'])
            self.assertTrue(all('{' not in s[2] for s in story['steps']))
        m=D.cfg()['stories'][0]
        m['model']['f']['likho']='3.2*t**2'
        sample=D.story(m)
        self.assertEqual(sample['data'][0]['slope'],12.8)
        self.assertIn('12.8',sample['steps'][-1][2])
        altered=D.cfg()['stories'][1]
        altered['model']['poocho']['par']=6
        self.assertEqual(D.story(altered)['data'][0]['slope'],9)

    def test_sources_and_export(self):
        uses=load('bie/brain/seema_view/istemal.json')
        self.assertEqual(len(set(t['source'] for t in uses)),8)
        self.assertTrue(all(all(t.get(k) for k in ['formula','kahan','kyun','kab_nahi','dekha']) for t in uses))
        html=D.build()
        self.assertIn("connect-src 'none'",html)
        self.assertNotRegex(html,r'<(?:script|link|img|audio|iframe)\b[^>]*(?:src|href)=["\x27]https?://')
        self.assertIn('function thingsStep(',html)
        self.assertIn('window.BIEFilm.state().go',html)
        self.assertNotIn('/*__FILM__*/',html)
        self.assertNotIn(LOCK,html)

if __name__=='__main__':unittest.main()
