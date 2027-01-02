"""Is what a line says so, by the book's own text? (Kaam 44 and 44b, made by Astra, 2 January 2027; judged and mended by Claude. For work 8.6 of the mission; no script passes through it yet.)

Code finds the three sentences of a chapter that could decide a line (``poochho``), a reader (an AI) is shown these alone and says of the line and of its opposite whether they are so, each with the book's words, and code holds the two answers against each other and against the book
(``milao``): "sahi", "galat" or "nahi likha", with the sentence that decided it, or "pata nahi" with the reason. It takes two answers that agree and quote the book; it sends them back only when the words are not the book's (R1), the sentence is a question or a view that the book denies (R2), it
speaks of another thing, condition or unit (R3), or the book says the line itself elsewhere (R4). Nothing here knows of a subject.

Find and verify a line against one supplied chapter. Offsets count Unicode
code points, starting at zero. Only the search index is normalised. Every
passage is an unchanged slice of the original string, including line breaks.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import os
import re
import unicodedata
from collections import Counter, defaultdict
from decimal import Decimal
from functools import lru_cache
from pathlib import Path

from . import daave, gawah, gyaan, kitab_panna as panna, tathya

# Retrieval. Keep a separate view for scoring so OCR clean-up cannot alter quotes.
_SPACE = re.compile(r'\s+')
_END = re.compile(r"""[.?!।]+[)”’"']*(?=\s|$)""")
_ABBR = re.compile(r'(?:(?i:\b(?:figs?|eqs?|e\.g|i\.e|no|dr|prof|mr|mrs|ms|vs|vol|pp|sec|ch|approx))|\b[A-Z])\.$')
_JOIN = re.compile(r'(?<=[^\W\d_])[-\u00ad]\s*\n\s*(?=[a-z])')
_NUMBER = re.compile(r'\d+(?:\.\d+)?$')
_HEADER = re.compile(r'(?:reprint\s+)?(?:19|20)\d{2}\s*[-–]\s*\d{2,4}$', re.I)
_SECTION = re.compile(r'^(?:\d+(?:\.\d+)*\.?\s+)?[A-Z][A-Z\s&–-]{3,}$')
_START = re.compile(r"(?i)^(?:(?:and|but|hence|thus|so|however|therefore)[, ]+)?(?:it|its|this|these|that|those|they|their|such|there|he|she|his|her|the former|the latter)\b")
_FILL = frozenset("""an the to of is was be are were it by and for on or a as about that with at
from into in its if over through which their they these those this we he she them our your us
has have had so there but you will shall could would can may should must some do does did
because hence thus also only even when than such any all both alone during same other
therefore yet then very used use find means say says states implies tell tells given what why how still among after always ever never not no without
hai hain ka ki ke mein bhi se hua kya sirf hi nahi ho tha aur""".split())
_DIRECTION = frozenset("""high low higher lower greater less more few increase increases increased
increasing decrease decreases decreasing decreased reduces reduced reduce reducing rise rises
falls large larger largest smaller small positive negative up down first last""".split())
_ALIAS = re.compile('|'.join('(?P<e%d>(?<![\\w⁺])(?:%s)(?!\\w))'%(i, '|'.join(pats))
                              for i, pats in enumerate(gyaan.NAMES.values())), re.I)
_KEYS = tuple(gyaan.NAMES)

def _plain(s):
    return _SPACE.sub(' ', unicodedata.normalize('NFKC', _JOIN.sub('', s)).replace('−', '-').replace('–', '-').replace('’', "'")).strip()

# Small orthographic changes apply to search terms only, never to raw evidence.
def _spelling(w):
    w = re.sub(r'([a-z]{3,})enc(e|es)$', r'\1ens\2', w)
    w = re.sub(r'([a-z]{3,})is(ation|e|ed|es|ing)$', r'\1iz\2', w)
    return re.sub(r'([a-z]{3,})our(s?)$', r'\1or\2', w)


def _variants(w):
    """Related forms used as weaker search keys, not assertions of identity."""
    w = _spelling(w.lower())
    if not w.isalpha() or len(w) < 4:
        return set()
    out = {_stem(w)}
    for suffix in ('ied', 'ies', 'ing', 'ers', 'er', 'ed', 'es', 's', 'ation', 'ion', 'al', 'ly'):
        if w.endswith(suffix) and len(w)-len(suffix) >= 3:
            root = w[:-len(suffix)]
            if suffix in ('ied', 'ies'):
                root += 'y'
            if root[-1] == root[-2] and root[-1] not in 'aeiou':
                root = root[:-1]
            out.update((_stem(root), _stem(root+'e')))
    return {x for x in out if len(x) >= 3}


_SWEEP = re.compile(r'(?i)\b(?:always|never|all|none|each|every|everywhere|sometimes|necessarily|'
                    r'without exception|invariably|any|har baar|har|kabhi|hamesha|sada|zaroori)\b')
_EXCEPTION = re.compile(r"(?i)\b(?:(?:may|might|can|need|does|do|will|could|must)\s+(?:sometimes\s+)?"
                        r"(?:not|no|fail|lack|be absent|be without)|cannot|not (?:all|always|every|necessarily)|"
                        r"no longer|on occasion|occasionally|sometimes|except|unless|not in every|not the case|"
                        r"without any|there (?:is|are|was|were|may be|might be|can be) no|(?:may|might|can) be no|in some cases|not required|not inevitable|doesn't|never|lacks?)\b")


def _symbol_groups(raw):
    """Derive only chapter-local name links. Use the matching final initials
    of long forms, or a nearby noun with a mixed-case or numbered symbol.
    Ambiguous symbols are dropped instead of linking unrelated concepts."""
    text = _plain(raw)
    proposals = defaultdict(set)
    short = r'[A-Z][A-Za-z0-9]{0,9}(?:[+-])?'
    def propose(name, code):
        if re.fullmatch(r'[IVX]{2,}|[A-Z][a-z]{2,}', code):
            return
        if name and name.casefold() != code.casefold() and name.casefold() not in _FILL:
            proposals[code].add(name.casefold())
    def expansion(words, code):
        letters = ''.join(c.lower() for c in code if c.isupper())
        if len(letters) >= 2:
            for j in range(len(words)-1, -1, -1):
                tail = words[j:]
                initials = ''.join(w[0].lower() for w in tail if w.lower() not in ('the','of','and','in','for'))
                if initials == letters:
                    return ' '.join(tail)
        if words[-1].lower() in _FILL or (len(code) == 1 and code != words[-1][0].upper()):
            return None
        if re.fullmatch(r'[A-Z][a-z]?[+-]?', code):
            return words[-1]
        if len(words[-1]) >= len(code) and words[-1][0].upper() == code[0] and (len(code) <= 2 or words[-1].isupper()):
            return words[-1]
    for m in re.finditer(r'(?<![\d)])\(\s*('+short+r')\s*\)(?!\w)', text):
        prev = re.search(r'(?<![\w-])(?:[A-Za-z][A-Za-z-]*\s+){1,8}$', text[max(0,m.start()-130):m.start()].rstrip()+' ')
        if prev:
            propose(expansion(prev[0].split(), m[1]), m[1])
    for m in re.finditer(r'\b('+short+r')\s*\(([a-zA-Z-]+(?: [a-zA-Z-]+){0,6})\)', text):
        if (m[1].isalpha() and (m[1].isupper() or len(m[1]) == 2)
                and (len(m[1]) >= 2 or m[1] == m[2][0].upper())
                and m[1].lower() not in _FILL and not re.search(r'\b[IVX]+$', m[2])):
            if len(m[2]) > 3 and m[2].lower() not in _FILL:
                propose(m[2], m[1])
    for m in re.finditer(r'\b([A-Za-z]{3,}) (?i:is (?:denoted|represented|symbolised|symbolized) by|has (?:the )?symbol|is written as) ('+short+r')\b',text):
        propose(m[1],m[2])
    for m in re.finditer(r'\b('+short+r') (?i:is the (?:chemical )?symbol for|denotes|stands for|represents) ([A-Za-z]{3,})\b',text):
        if not re.search(r'\b[A-Z][A-Za-z]*\d+\s+$', text[max(0, m.start()-24):m.start()]):
            propose(m[2],m[1])
    result = []
    for code, names in sorted(proposals.items()):
        if len(names) != 1:
            continue
        name = next(iter(names))
        terms = frozenset(_terms(name))
        if terms:
            result.append((code, terms, re.compile(r'(?<!\w)'+re.escape(code)+r'(?!\w)')))
    return result


def _stem(w):
    # Deliberately shallow, and used ONLY for retrieval.
    if not w.isalpha() or len(w) < 4:
        return w
    w = _spelling(w)
    if w.endswith('ies') and len(w) > 4:
        return w[:-3]+'y'
    if w.endswith('s') and not w.endswith(('ss', 'is', 'us', 'ous')):
        w = w[:-1]
    for tail in ('ation', 'tion', 'ing', 'ed', 'ly', 'es'):
        if len(w) > len(tail)+3 and w.endswith(tail):
            w = w[:-len(tail)]
            if len(w) > 4 and w[-1] == w[-2]:
                w = w[:-1]
            break
    return w[:-1] if len(w) > 4 and w.endswith('e') else w

@lru_cache(maxsize=8192)
def _terms(s):
    raw = _plain(s)
    words = []
    # Use BIE's existing entity aliases as extra index terms, never as answers.
    for w in panna.tokens(raw):
        for p in w.split('-'):
            p = p.strip("+'").removesuffix("'s")
            if p and p not in _FILL:
                words.append(_stem(p))
    for m in _ALIAS.finditer(s):
        words.append('@'+_KEYS[int(m.lastgroup[1:])])
    for m in re.finditer(r'\b([A-Za-z]{2,})\s+([a-zA-Z]|[IVX]{1,4})\b', raw):
        if m[1].lower() not in _FILL and m[2] != 'a':
            words.append('#'+m[1].lower()+m[2].lower())
    return tuple(words)

def _body(raw):
    """Yield non-furniture lines with original offsets. Repeated running
    heads are removed only next to page breaks or standalone page numbers."""
    rows = list(re.finditer(r'[^\r\n\f]+', raw))
    page = set()
    for j, m in enumerate(rows):
        if '\f' in raw[rows[j-1].end() if j else 0:m.start()]:
            page.update(range(j, min(j+4, len(rows))))
    for j, m in enumerate(rows):
        s = m[0].strip()
        if not s:
            continue
        a = m.start()+len(m[0])-len(m[0].lstrip())
        if _HEADER.fullmatch(s) or j in page and (s.isdigit() or _SECTION.fullmatch(s)):
            continue
        if re.fullmatch(r'[-–•⊳●◆\s]+|\([a-z]\)|(?:Fig(?:ure)?\.?|Table)\s+\d+(?:\.\d+)*', s):
            continue
        if len(s.split()) <= 4 and re.search(r'[=]', s) and not re.search(r'[.!?]$', s):
            continue
        if len(s.split()) == 1 and not re.search(r'\w', s):
            continue
        yield a, s

def _sentences(raw):
    # Each surviving chunk maps to a single original interval. Sparse page
    # furniture and a line-end hyphen can be ignored for scoring, never spliced
    # together to manufacture a witness.
    blocks = []
    buf = []
    rows = list(_body(raw))
    for ix, (start, s) in enumerate(rows):
        following = rows[ix+1][1] if ix+1 < len(rows) else ''
        if (re.fullmatch(r'[A-Z][a-z]+(?:-[A-Z][a-z]+)?(?: (?:[A-Z][a-z]+|of|and|or|the)){1,5}', s)
                and re.match('[A-Z]', following) and (s.split()[0].lower() == following.split()[0].lower()
                or re.match(r'(?:A|An|The|Have|What|When|In) ', following))):
            if buf:
                blocks.append(buf)
                buf = []
            continue
        title = bool(_SECTION.fullmatch(s) or re.match(r'^\d+\.\d+(?:\.\d+)?\s+[A-Z]', s))
        if title and len(s.split()) < 15 and not re.search(r'[?!.,;]$', s):
            if buf and not buf[-1][1].endswith(('.', ':', ',', '-')):
                blocks.append(buf)
                buf = []
            continue
        if buf:
            prev_end = buf[-1][0]+len(buf[-1][1])
            gap = raw[prev_end:start]
            # Captions and formula blocks often lack a final full stop.
            if ('\f' in gap and any(re.match(r'^(?:Fig\.|Figure|Table) ', part) for _, part in buf[-4:]) or
                   re.match('[A-Z]', s) and ('\f' in gap or
                    gap.count('\n') > 1 and re.search(r'[=∆→]', raw[max(0, prev_end-70):start]))):
                blocks.append(buf)
                buf = []
        if buf and (s.startswith(('• ', '⊳ ', '● ')) or start-buf[-1][0]-len(buf[-1][1]) > 650):
            blocks.append(buf)
            buf = []
        buf.append((start, s))
    if buf:
        blocks.append(buf)
    for block in blocks:
        # Preserve punctuation, including decimals, initials and parenthesised units.
        tmp = []
        pos = []
        for start, s in block:
            if tmp:
                tmp.append('\n')
                pos.append(start-1)
            tmp.append(s)
            pos.extend(range(start, start+len(s)))
        content = ''.join(tmp)
        cuts = [0]
        for m in _END.finditer(content):
            prev = content[max(cuts[-1], m.start()-12):m.end()]
            if m[0].endswith(')') and re.match(r'\s+[a-z]', content[m.end():]):
                continue
            if _ABBR.search(prev) and not re.search(r'\d\s*[a-zA-Z]\.$', prev):
                # Distinguish abbreviations from a variable before a new sentence.
                if not re.search(r'\b[A-Z]\.$', prev):
                    continue
                if not re.match(r'\s+(?:The|This|That|It|We|An?|If|In|For|Here|When|But|Then|However)\b', content[m.end():]):
                    continue
            cuts.append(m.end())
        cuts.append(len(content))
        for i, j in zip(cuts, cuts[1:]):
            frag = content[i:j].strip()
            if not frag:
                continue
            a = i+len(content[i:j])-len(content[i:j].lstrip())
            b = a+len(frag)
            if len(frag.split()) < 2 or not re.search(r'[^\W\d_]{2}', frag):
                continue
            yield pos[a], pos[b-1]+1, _plain(frag)

# Short relation families used only to expand search. A link is not a
# statement of identity. Every expansion still has to meet a chapter term.
_ACTIONS = tuple(frozenset(_stem(w) for w in group.split()) for group in (
    'capture accept acceptor bind trap catch fix fixation',
    'constant uniform unchanged steady',
    'occur occurs happen happens',
    'increase rise grow higher larger greater',
    'decrease fall drop reduce lower smaller less',
    'intense intensity strong high',
    'keep continue further',
    'location site place',
    'produce make form yield',
))


def _query(row):
    line = str(row.get('line') or '')
    en = str(row.get('en') or '')
    return (en or line), line

class Chapter:
    """In-memory index for a single chapter. No filesystem or model access."""
    def __init__(self, text):
        self.text = text
        self.rows = list(_sentences(text))
        self.flow = {a: s for a, _, s in self.rows}
        self.words = [_terms(s) for _, _, s in self.rows]
        self.bags = [set(w) for w in self.words]
        self.links = _symbol_groups(text)
        self.forms = defaultdict(set)
        for i, (_, _, sentence) in enumerate(self.rows):
            for word in re.findall(r'[a-zA-Z]{4,}', sentence.lower()):
                root = _stem(word)
                if root in self.bags[i]:
                    for var in _variants(word):
                        self.forms[var].add(root)
            for code, _, pattern in self.links:
                if pattern.search(sentence):
                    self.bags[i].add('~'+code)
        self.pairs = [set(zip(w, w[1:])) for w in self.words]
        self.where = defaultdict(set)
        for i, bag in enumerate(self.bags):
            for t in bag:
                self.where[t].add(i)
        self.terms = set(self.where)
        n = len(self.rows)
        self.w = {}
        directions = {_stem(w) for w in _DIRECTION}
        for t, indices in self.where.items():
            factor = .34 if _NUMBER.fullmatch(t) else .49 if t in directions else .67 if t.startswith('@') else 1
            self.w[t] = factor*math.log1p((n+.5)/(len(indices)+.5))
        self.base = panna.tol([s for _, _, s in self.rows])
        self.basewords = [panna.tokens(s) for _, _, s in self.rows]

    def alias_keys(self, query):
        words = set(_terms(query))
        for code, name, pattern in self.links:
            if name <= words or pattern.search(_plain(query)):
                yield code, name

    def _expand(self, q, en):
        # Condition on a missing verb, a locative question or an incomplete
        # match. Avoid topic-specific word banks.
        v = set(q)
        extra = set()
        if re.search(r'(?i)\b(?:takes? place|occurs?) (?:in|at|on)\b', en):
            extra.update((_stem('occurs'), _stem('happens')))
        for group in _ACTIONS:
            if (v & group)-self.terms or _stem('constant') in v & group:
                extra.update(group)
        for word in v-self.terms:
            if word.isalpha() and len(word) >= 7:
                extra.update(word[i:] for i in range(3, len(word)-3) if word[i:] in self.terms)
        return (extra & self.terms)-v

    def _ref_after(self, i):
        if i+1 >= len(self.rows):
            return False
        return _START.search(self.rows[i+1][2]) or re.search(r'(?i)\b(?:it|this|that|these|those|they)\b', self.rows[i+1][2][:35])

    def _near(self, i, scores):
        near = [k for k in (i-1, i+1) if 0 <= k < len(self.rows)]
        if not near:
            return None
        def rate(k):
            a, b, s = self.rows[i]
            x, y, t = self.rows[k]
            gap = max(x-b, a-y)
            ref = bool(_START.search(s if k < i else t))
            return scores.get(k, 0)+(.19 if ref else 0)+(.018 if k < i else 0)-min(.22, gap/700)
        return max(near, key=rate)

    def _location_pair(self, en):
        """When the named process and site do not co-occur, use a naming
        sentence to search for the book's own description at that site.
        These are search hints only. They cannot trigger a code accusation."""
        match = re.fullmatch(r'(?i)(.+?) (?:takes place|occurs|happens|is located) (?:in|at|on) (.+?)[.]?', _plain(en))
        if not match:
            return ()
        left, right = [{t for t in _terms(x) if not t.startswith(('@', '#'))} for x in match.groups()]
        if not left or not right:
            return ()
        def candidates(terms):
            return set.intersection(*(self.where.get(t, set()) for t in terms))
        named, sites = candidates(left), candidates(right)
        if named & sites or not named or not sites:
            return ()
        links = []
        for i in sorted(named):
            desc = self.rows[i][2]
            if not re.search(r'(?i)\b(?:called|named|known as|referred to as|also called|termed)\b', desc):
                continue
            if '?' in desc or _NEG.search(desc):
                continue
            for j in sorted(sites):
                body = self.rows[j][2]
                if not re.search(r'(?i)\b(?:takes?|taking) place|\b(?:occurs?|happens?|situated|located)\b', body):
                    continue
                if '?' in body or len(body.split()) > 65:
                    continue
                overlap = (self.bags[i] & self.bags[j])-left-right
                key = [t for t in overlap if t.isalpha() and len(t) > 4 and len(self.where[t]) <= max(5, len(self.rows)//20)]
                if key:
                    links.append((max(self.w[t] for t in key), i, j))
        if not links:
            return ()
        _, a, b = max(links)
        return (a, b)

    def search(self, row):
        en, line = _query(row)
        q = _terms(en)
        primary = set(q) & self.terms
        extras = (set(_terms(line)) & self.terms)-primary
        weights = {t: self.w[t]*(1 if t in primary else .55) for t in primary | extras}
        expansion = self._expand(q, en)
        for t in expansion:
            weights[t] = max(weights.get(t, 0), self.w[t]*.55)
        forms = set()
        for word in re.findall(r'[a-zA-Z]{4,}', en.lower()):
            if word in _FILL:
                continue
            for var in _variants(word):
                forms.update(self.forms.get(var, ()))
        forms -= primary | extras | expansion
        for t in forms:
            weights[t] = self.w[t]*.32
        links = list(self.alias_keys(en+' '+line))
        linked = set()
        for code, name in links:
            for t in name | {'~'+code}:
                if t in self.w:
                    weights[t] = max(weights.get(t, 0), self.w[t]*.92)
                    linked.add(t)
        scope = bool(_SWEEP.search(en+' '+line))
        if not weights:
            return []
        den = math.fsum(weights.values())
        pairs = set(zip(q, q[1:]))
        qs = panna.tokens(en)
        hits = set().union(*(self.where[t] for t in weights))
        scores = {}
        for i in hits:
            common = self.bags[i] & weights.keys()
            covered = math.fsum(weights[t] for t in common)/den
            close = len(pairs & self.pairs[i])/max(1, len(pairs))
            surface = panna.milta(qs, self.basewords[i], self.base)
            score = .70*covered/(.88+.12*len(self.bags[i])/14)+.20*close+.10*surface
            sent = self.rows[i][2]
            if sent.endswith('?') and not (self._ref_after(i)):
                score *= .68
            if re.search(r'(?i)^(?:read each|select the|state whether|identify|explain|discuss|choose|fill in|table |fig\.|figure |match the|note carefully)', sent):
                score *= .60
            if re.search(r'(?i)\b(?:fig\.|figure|table)\s*\d', sent) and not sent.endswith(('.', '!', '?')):
                score *= .35
            if re.search(r'(?i)(?:is it true|correct or incorrect|true or false|fill in the|which of the following)', sent):
                score *= .55
            if not sent.endswith(('.', '!', '?', '।', ')', '”', '’')):
                score *= .85
            if expansion and common & expansion and common & primary:
                score += .06
                if re.search(r'(?i)\b(?:occurs?|takes? place) (?:in|at|on)\b', sent) and re.search(r'(?i)\b(?:occurs?|takes? place) (?:in|at|on)\b', en):
                    score += .12
            # A claim about an unbounded trend needs a counterexample
            # search as well as the local slope at ordinary levels.
            if re.search(r'(?i)\b(?:keeps?|continues?|always|without limit)\b', en):
                if common & primary and re.search(r'(?i)\b(?:beyond|no further|does not|limit|saturation|only up to|stops?)\b', sent):
                    score += .17
            if scope and _EXCEPTION.search(sent) and common & (primary | linked):
                # Look for counterexamples even when the line states a universal.
                score += .24*min(1., len(common)/max(1, min(2, len(primary))))
            if common & linked and common-linked:
                score += .13
            scores[i] = score
        ranked = []
        for i, base in scores.items():
            near = self._near(i, scores)
            bonus = 0
            if near is not None:
                more = (self.bags[near]-self.bags[i]) & weights.keys()
                bonus = .33*math.fsum(weights[t] for t in more)/den
            ranked.append((base+bonus, i, near))
        pair = self._location_pair(en)
        for i in pair:
            ranked.append((1+scores.get(i, 0), i, self._near(i, scores)))
        out = []
        used = set()
        for score, i, near in sorted(ranked, key=lambda x:(-round(x[0], 10), x[1])):
            if i in used and i not in pair:
                continue
            a, b, _ = self.rows[i]
            x, y, _ = self.rows[near] if near is not None else (a, b, '')
            lo, hi = min(a, x), max(b, y)
            if hi-lo > max(1600, b-a+900) or max(a-y, x-b) > 400:
                lo, hi = a, b
                near = None
            passage = self.text[lo:hi]
            if any(_plain(d['vaakya']) == _plain(self.text[a:b]) for d in out):
                continue
            out.append(dict(vaakya=self.text[a:b], kahan=a, ant=b, paas=self.text[x:y] if near is not None else '',
                       paas_kahan=x if near is not None else None, passage=passage, start=lo, end=hi, score=round(score, 6)))
            used.add(i)
            if near is not None:
                used.add(near)
            if len(out) == 3:
                break
        # If a frequent object was lost behind a rare subject, reserve
        # one location for the object's predicate. Prefer a clause with a
        # matching action over a coincidental occurrence in a list.
        covered = set().union(*[set(_terms(p['passage'])) for p in out])
        left = primary-covered
        if left and len(out) == 3 and not pair:
            candidates = [(s, i, j) for s, i, j in ranked if left & self.bags[i] and self.bags[i] & expansion]
            # If the first two results cover the same words as the third,
            # use its slot for a missed subject with contextual support.
            earlier = {t for p in out[:2] for t in _terms(p['passage'])}
            if not candidates and not (set(_terms(out[2]['passage'])) & (primary-earlier)):
                candidates = [(s, i, j) for s, i, j in ranked if left & self.bags[i]
                              and len(primary & self.bags[i]) >= 3 and s >= .65*out[2]['score']]
            if candidates:
                score, i, near = max(candidates, key=lambda t:(round(t[0], 10), -t[1]))
                a, b, _ = self.rows[i]
                x, y, _ = self.rows[near] if near is not None else (a, b, '')
                lo, hi = min(a, x), max(b, y)
                if hi-lo < 1600 and max(a-y, x-b) < 400:
                    out[2] = dict(vaakya=self.text[a:b], kahan=a, ant=b, paas=self.text[x:y] if near is not None else '',
                                paas_kahan=x if near is not None else None, passage=self.text[lo:hi],
                                start=lo, end=hi, score=round(score, 6))
        # A claim about every one, or about one that may be without it: one of
        # the three places goes to the sentence that tells of an exception.
        sent = lambda p: _EXCEPTION.search(_plain(p['vaakya'])) and set(_terms(p['vaakya'])) & (primary | linked)
        if scope and len(out) == 3 and not pair and not any(sent(p) for p in out):
            told = [(s, i, j) for s, i, j in ranked if _EXCEPTION.search(self.rows[i][2]) and self.bags[i] & (primary | linked) and s >= .3*out[2]['score']]
            if told:
                score, i, _ = max(told, key=lambda q: (round(q[0], 10), -q[1]))
                a, b, _ = self.rows[i]
                out[2] = dict(vaakya=self.text[a:b], kahan=a, ant=b, paas='', paas_kahan=None, passage=self.text[a:b],
                              start=a, end=b, score=round(score, 6))
        return out

def dhoondho(line, en, kitaab):
    """Return at most three original passages. Pass a Chapter to reuse its index."""
    book = kitaab if isinstance(kitaab, Chapter) else Chapter(kitaab)
    return book.search(dict(line=line, en=en))


# B. Only closed comparisons can produce a verdict. A similarity score never can.

_UNKNOWN = 'pata nahi'
_NONE = 'nahi likha'
_TRUE = 'sahi'
_FALSE = 'galat'
_NEG = re.compile(r"(?i)\b(?:not|no|never|neither|cannot|without|nahi|nahin|bina|rather than)\b|n't\b")
_SOFT = re.compile(r"(?i)\b(?:may|might|can|could|possibly|perhaps|generally|usually|sometimes|"
                   r"nearly|approximately|about|roughly|up to|at (?:least|most)|more than \d|less than \d|"
                   r"some|many|often|occasionally|either|unless|almost|typically|around|one of|between)\b")
_HYP = re.compile(r"(?i)\b(?:suppose|imagine|assuming|assume|believed|thought|claimed|asked (?:if|whether|why|what|how)|suggested|"
                  r"incorrect|untrue|false|wrong|predict|whether|example of|misconception|myth)\b|[?‘“\"]")
_SCALE = re.compile(r'(?i)\b(?:always|only|never|every|all|sometimes|some|usually|generally|occasionally|often|may|can|might|must)\b')
_VAGUE = re.compile(r"^(?:it|this|that|there|he|she|they|these|those|such|its|their|his|her)\b", re.I)
_TOKEN = re.compile(r"@[a-z_0-9]+|\d+(?:\.\d+)?|[^\W\d_]\w*(?:[-'][a-zA-Z]+)*|[^\s]")
_REVERSE = {}
for _a, _b in (('increase', 'decrease'), ('increases', 'decreases'), ('increased', 'decreased'),
              ('increasing', 'decreasing'), ('rises', 'falls'), ('positive', 'negative'),
              ('higher', 'lower'), ('larger', 'smaller'), ('more', 'less'), ('greater', 'less'),
              ('greater', 'smaller'), ('easy', 'hard'), ('easy', 'difficult'), ('stronger', 'weaker'), ('earlier', 'later'), ('before', 'after'),
              ('above', 'below'), ('inside', 'outside'), ('parallel', 'perpendicular'),
              ('upward', 'downward'), ('same', 'opposite'), ('cheaper', 'costlier'),
              ('always', 'never'), ('first', 'last'), ('inward', 'outward')):
    _REVERSE.setdefault(_a, set()).add(_b)
    _REVERSE.setdefault(_b, set()).add(_a)
_NUM_WORDS = {w: str(i) for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve'.split())}
_UNIT = re.compile(r'\b(?:in|at|every|to|of|is|are|was|were|has|have|had|of|lasts|takes|needs|requires|contains|equals|exactly) (\d+(?:\.\d+)?)\b')
_SUSPICIOUS = re.compile(r'[=<>×÷±→\[\]^*/~≠≤≥⁰¹²³⁴-⁹]|(?<!\w)[+−-]\s*\d|\d\s*[-–—,]\s*\d')
_QUAL = re.compile(r"\b(?:if|even if|except|unless|either|but|sometimes|often|generally|may|in some|some|occasionally|at times|can|also|never|not|always|only|all|every|no)\b")


def _sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def _claims(en, ref):
    """Use the writer's existing daave slots. The reader's prior knowledge is
    never a source, even when it recognises the relation."""
    out = []
    for c in gyaan.read(en):
        rel = c['relation']
        if rel not in daave.SLOTS:
            continue
        d = {'relation': rel, 'book': ref}
        d.update({k: c[k] for k in daave.SLOTS[rel] if c.get(k) is not None})
        if c.get('negated'):
            d['negated'] = True
        if not daave.problems([d]):
            out.append(d)
    if not out:
        # Only populate slots the wording supplies. Unknown arguments are
        # never inferred from prior knowledge or a candidate quotation.
        raw = _plain(en).rstrip('.')
        m = re.fullmatch(r'(.+?) (?:is located|occurs|takes place|is found) (?:at|in|on) (.+)', raw, re.I)
        if m:
            out.append(dict(relation='site', process=m[1], place=m[2], book=ref))
        m = re.fullmatch(r'(.+?) in (.+?) is (higher|lower|greater|less) than (?:in )?(.+)', raw, re.I)
        if m:
            out.append(dict(relation='compare', quantity=m[1], place=m[2], other=m[4], direction=m[3], book=ref))
        m = re.fullmatch(r'(.+?) (?:moves|flows|travels|is transferred) from (.+?) to (.+)', raw, re.I)
        if m:
            out.append(dict(relation='move', thing=m[1], frm=m[2], to=m[3], book=ref))
        m = re.fullmatch(r'(?:For|for) (?:each|every) (.+?), (\d+) (\w+) and (\d+) (\w+) are (?:needed|required)', raw)
        if m:
            out.extend(dict(relation='count', value=m[i], counted=m[i+1], per=m[1], book=ref) for i in (2, 4))
        m = re.fullmatch(r'(.+?) (?:occurs before|precedes|comes before) (.+)', raw, re.I)
        if m:
            out.append(dict(relation='order', frm=m[1], to=m[2], book=ref))
    if not out and en.strip():
        out = [dict(relation='other', says=en, book=ref)]
    return out


def _clean(s):
    # Accent, index and sign handling must be stricter than for retrieval.
    s = _SPACE.sub(' ', _JOIN.sub('', s).translate(gawah.SUB)).strip().rstrip('.।')
    s = re.sub(r'\b(in|on|after|before|during|than) May\b', r'\1 month05', s)
    s = re.sub(r'^\([a-z]\)\s+', '', s)
    s = re.sub(r'(?i)^(?:thus|hence|therefore|so)\b,?\s+', '', s)
    s = re.sub(r'(?i),\s*(?:you may recall|as we know|as we have seen)\s*,', '', s)
    s = re.sub(r'(?i)^(?:he|she|they|we) (?:inferred|concluded|observed|found) that ', '', s)
    s = re.sub(r'(?i)\b([a-z]+) or simply \1 (?=(?:is|are)\b)', r'\1 ', s)
    s = re.sub(r'(?i)\((for [^()]*)\)$', r'\1', s)
    s = re.sub(r'(?i)\b(?:is|are) (?:called|known as|referred to as)\b', 'is called', s)
    s = re.sub(r'(?i), which (\w+s)\b', r' that \1', s)
    s = re.sub(r'(?i)\bis called (?:a|an) ', 'is called ', s)
    s = re.sub(r'(?i)\bis opposite to (?:the )?direction of ', 'is opposite to ', s)
    s = re.sub(r'(?i)\bis in (?:the )?direction of ', 'is parallel-to ', s)
    s = re.sub(r'(?i)\bis being regularly\b', 'is regularly', s)
    s = _ALIAS.sub(lambda m:' @'+_KEYS[int(m.lastgroup[1:])]+' ', s)
    s = re.sub(r'(?i)\bmore expensive\b', 'costlier', s)
    s = re.sub(r'(?i)\bless expensive\b', 'cheaper', s)
    s = re.sub(r'(?i)\b(?:cannot|can\s+not)\b', 'can not', s)
    items = []
    for token in _TOKEN.findall(s):
        w = token.casefold() if not (len(token) == 1 and token.isalpha()) else token
        if w in (',', 'the'):
            continue
        if w in _NUM_WORDS:
            w = _NUM_WORDS[w]
        if _NUMBER.fullmatch(w) and '.' in w:
            w = w.rstrip('0').rstrip('.')
        items.append(w)
    result = ' '.join(items)
    # Adverbial moved before/after an entire negative existential.
    m = re.fullmatch(r'(in .{1,75}) (there is no .+)', result)
    if m:
        result = m[2]+' '+m[1]
    return result


def _head_variants(b):
    # Expansion of a definition or a negative coordination can entail its head.
    yield b
    if ' is called ' in b and ' or ' in b.split(' is called ', 1)[1]:
        yield b.split(' is called ', 1)[0]+' is called '+b.split(' is called ', 1)[1].split(' or ')[0]
    if re.search(r'\bthere is no\b', b) and re.search(r' or [@\w]+$', b):
        yield b.rsplit(' or ', 1)[0]
    if b.startswith('there is no ') and ' or ' in b and ' in ' in b:
        m = re.fullmatch(r'(there is no .+) or [@\w]+( in .+)', b)
        if m:
            yield m[1]+m[2]


def _scope(q, b):
    # A restrictive word by itself proves nothing. Demand a matched, explicit
    # exception, or a positive counterexample to 'never'.
    def affirmative(t):
        return re.sub(r'\b(does|do|did) not always (\w+)\b',
                      lambda m:'always '+m[2]+('s' if m[1] == 'does' else 'ed' if m[1] == 'did' else ''), t)
    if ' not always ' in b and (b.replace(' not always ', ' always ') == q or affirmative(b) == q):
        return 'Kitaab ne hamesha hone ki baat saaf nakaari hai.'
    if ' not only ' in b and ' but also ' in b:
        left, right = b.split(' but also ', 1)
        if left.replace(' not only ', ' only ') == q and right.strip() and not _NEG.search(right):
            return 'Kitaab mein ek aur vikalp bhi hai. Sirf kehna galat hai.'
    if ' only ' in q and ' and ' in b and q.replace(' only ', ' ') == b.split(' and ', 1)[0]:
        tail = b.split(' and ', 1)[1]
        if re.fullmatch(r'(?:also )?[@\w]+(?: too| as well)?', tail) and re.search(r'\b(?:also|too|as well)\b', tail) and not _NEG.search(tail):
            return 'Kitaab mein doosra vikalp bhi saaf likha hai.'
    for word in ('sometimes', 'occasionally'):
        if (' never ' in q and q.replace(' never ', ' '+word+' ') == b or
                ' never ' in b and b.replace(' never ', ' '+word+' ') == q):
            return 'Kitaab mein kabhi-kabhi aisa hone ka zikr hai.'
        if ' always ' in q and q.replace(' always ', ' '+word+' not ') == b:
            return 'Hamesha ke daave ka apvaad kitaab mein hai.'


def _swap(q, b):
    # Reversing a symmetric statement or a cause that could work both ways
    # cannot justify 'galat'. Require exclusion, or an ordered instruction.
    m = re.fullmatch(r'(.+?) (?:rather than|not) (.+?) (is|was|does|has|makes|forms) (.+)', q)
    if m and b == f'{m[2]} not {m[1]} {m[3]} {m[4]}':
        return 'Kitaab ne dono ke kaam saaf alag likhe hain.'
    # Ignore a leading article in otherwise identical source phrases.
    q, b = [re.sub(r'\b(by|from) a (?=[a-z]{3,})', r'\1 ', v) for v in (q, b)]
    m = re.fullmatch(r'(.+) (from|to|in|by|at|with) (.+?) not (?:\2 )?(.+)', q)
    if m and b in (f'{m[1]} {m[2]} {m[4]} not {m[2]} {m[3]}',
                   f'{m[1]} {m[2]} {m[4]} not {m[3]}'):
        return 'Jis jagah ya srot ko line ne nakaara hai, kitaab usi ko batati hai.'
    m = re.fullmatch(r'(.+) (is|are|was|were) (.+) not (.+)', q)
    if m and b == f'{m[1]} {m[2]} {m[4]} not {m[3]}':
        return 'Kitaab mein haan aur naa ki bhoomika ulti hai.'
    order = r'(.+ (?:start|begin)(?:s)?)(?: from| with| at) (\S+) (.+? and (?:proceed|move|go)(?:s)? to) (?:more )?(\S+)( .+)?'
    a, c = re.fullmatch(order, q), re.fullmatch(order, b)
    if a and c and a[1] == c[1] and a[3] == c[3] and a[5] == c[5] and a[2] == c[4] and a[4] == c[2]:
        return 'Shuruaat aur aage ke kadam ka kram ulta hai.'


def _same_frame(q, b):
    """Both strings are full clauses. Never infer opposition from dissimilarity."""
    if not q or not b or q == b:
        return None
    # Example labels and alternatives do not assert a unique value.
    if re.search(r'\b(?:for example|an example|for instance|in one case|in another case|e g|another|sometimes also)\b', q+' '+b):
        return None
    scope = _scope(q, b)
    if scope:
        return scope
    swapped = _swap(q, b)
    if swapped:
        return swapped
    if _SOFT.search(q) or _SOFT.search(b):
        return None
    if re.search(r'\b(?:on|at|near|within|under|over) (?:certain|various|different)\b', q+' '+b):
        return None
    if ('never' in q.split() or 'never' in b.split()) and q.replace(' never ', ' always ') == b.replace(' never ', ' always '):
        return 'Kabhi nahi aur hamesha ek doosre ke vipreet hain.'
    if not re.search(r'\b(?:and|or|only|all|every|always|never|if|except|both|but|unless|necessarily|either|until|while|when|as|given|also|just|even|necessarily|merely|quite|exactly)\b', q+' '+b):
        for neg, pos in ((q, b), (b, q)):
            plain = re.sub(r'\b(does|do) not ([a-z]+)\b', lambda m:m[2]+('s' if m[1] == 'does' else ''), neg)
            if neg.count(' not ') == 1 and not _NEG.search(pos) and pos in (neg.replace(' not ', ' '), plain):
                return 'Baaki vaakya ek hai. Kitaab aur line mein mana karne ka arth ulta hai.'
    if _NEG.search(q) or _NEG.search(b):
        return None
    x, y = q.split(), b.split()
    if len(x) != len(y) or len(x) < 2:
        return None
    diff = [i for i, (a, c) in enumerate(zip(x, y)) if a != c]
    if not diff:
        return None
    if len(diff) == 1:
        i = diff[0]
        if i and y[i] in _REVERSE.get(x[i], ()) and not ({'or', 'unless', 'either', 'except', 'but'} & set(x)):
            if any(k in x[:i] for k in ('under', 'provided', 'assuming', 'where', 'while')):
                return None
            if 'when' in x[:i] and x[0] != 'when':
                return None
            if any(k in x[:i] for k in ('one', 'any', 'some', 'each', 'different', 'either', 'every', 'all')):
                return None
            # Conditions and subject modifiers are not assertions. A changed
            # antecedent must never be read as a reversal of the consequence.
            if any(k in x[:i] for k in ('when', 'as', 'after', 'before', 'with', 'during')):
                if 'when' not in x[:i] or not any(t in _REVERSE for t in x[:i]):
                    return None
            if 'when' in x[i:] and set(x[:i]) & {'is', 'are'} and x[i] in ('increases', 'decreases'):
                return None
            if 'if' in x and not ('then' in x[:i] or 'if' in x[i:]):
                return None
            if x[i] in ('higher', 'lower', 'greater', 'less', 'more', 'smaller', 'larger') and any(_NUMBER.fullmatch(t) for t in x):
                return None
            if x[i] in ('increases', 'decreases', 'rises', 'falls') and ('as' in x or 'when' in x) and 'when' not in x[i:] and 'as' not in x[i:]:
                if not any(t in _REVERSE for t in x[:i]):
                    return None
            if i < len(x)-1 and x[i+1] in ('is', 'are', 'was', 'were', 'than', 'of') and x[i] in ('first', 'last', 'positive', 'negative'):
                return None
            if x[i] in ('first', 'last'):
                return None
            if x[i] not in {'increase', 'decrease', 'increases', 'decreases', 'increased', 'decreased', 'rises', 'falls', 'always', 'never'}:
                if not set(x[:i]) & {'is', 'are', 'was', 'were', 'be', 'become', 'becomes', 'remains', 'lies', 'moves', 'occurs', 'has', 'have', 'had', 'gives', 'shows', 'travels', 'flows', 'goes', 'takes'}:
                    return None
                if set(x[i+1:]) & {'is', 'are', 'were', 'was', 'becomes', 'increases', 'decreases'}:
                    return None
            return f'Baaki baat ek hai. Line mein {x[i]} aur kitaab mein {y[i]} hai.'
    if not all(_NUMBER.fullmatch(x[i]) and _NUMBER.fullmatch(y[i]) for i in diff):
        return None
    if len(diff) != 1:
        return None
    i = diff[0]
    if i == 0 or not any(m.start(1) == len(' '.join(x[:i]))+1 for m in _UNIT.finditer(q)):
        return None
    if {'or', 'not', 'if', 'only', 'than', 'above', 'below', 'around', 'until', 'before', 'afterwards', 'during', 'between', 'minimum', 'maximum', 'when', 'within', 'under', 'while', 'from', 'another', 'either'} & set(x):
        return None
    if any(_NUMBER.fullmatch(t) for t in x[max(0, i-2):i]+x[i+1:i+3]):
        return None
    dates = all(re.fullmatch(r'[1-2]\d{3}', t) for t in (x[i], y[i]))
    if x[i-1] == 'in':
        # A second observation at a different date is not an error.
        if not dates or i != len(x)-1:
            return None
        if not set(x[:i]) & {'invented', 'discovered', 'born', 'died', 'founded', 'established', 'first', 'last', 'began', 'started', 'created', 'formed', 'published', 'independence'}:
            return None
    elif x[i-1] == 'every':
        if not re.match(r'^(?:\w+)(?: since \d{4})?$', ' '.join(x[i+1:])):
            return None
    elif x[i-1] == 'of':
        if i < 2 or x[i-2] not in ('factor', 'total', 'rate', 'period', 'number', 'interval', 'length', 'age'):
            return None
    elif x[i-1] not in ('is', 'are', 'was', 'were', 'has', 'have', 'had', 'lasts', 'takes', 'needs', 'requires', 'contains', 'equals', 'exactly'):
        return None
    if any(t in {'is', 'are', 'was', 'were', 'can', 'has', 'have', 'gives', 'causes', 'increases', 'decreases', 'allows', 'makes', 'changes', 'results', 'as', 'each', 'also', 'and'} for t in x[i+1:]):
        return None
    if not dates and x[i-1] != 'every' and len(x[i+1:]) > 3 and not (x[i-1] == 'of' and x[i+1] == 'for'):
        return None
    label = 'Saal' if dates else 'Ginti'
    return label+' alag hai. '+', '.join(f'Line mein {x[i]} aur kitaab mein {y[i]}' for i in diff)+'.'


def _counts(q, b):
    # A shared per-unit frame, two term-bound coefficients. A permutation
    # is checked by pair, never by comparing the unordered set of numbers.
    pat = (r'(for (?:each|every) .+?) (\d+) (?:[a-z]+ of |of )?([@\w]+) and '
         r'(\d+) (?:[a-z]+ of |of )?([@\w]+) (are (?:required|needed))')
    a, c = re.fullmatch(pat, q), re.fullmatch(pat, b)
    if not a or not c or a[6] != c[6]:
        return None
    x, y = a[1].split(), c[1].split()
    # Do not silently discard different measurement or packaging units.
    def units(t):
        return re.findall(r'\b\d+ ([a-z]+) of ', t)
    uq, ub = units(q), units(b)
    if uq != ub and (uq or len(set(ub)) != 1 or x == y):
        return
    # Omitted count noun is allowed only if repeated as the common unit.
    if x != y:
        if len(y) != len(x)+1:
            return None
        skipped = [w for i, w in enumerate(y) if y[:i]+y[i+1:] == x and ' '+w+'s of ' in b]
        if not skipped:
            return None
    def pairs(m):
        return [dict(relation='count', value=m[i], counted=m[i+1], per=m[1]) for i in (2, 4)]
    u, v = pairs(a), pairs(c)
    if daave.problems(u+v) or a[3] == a[5] or {a[3], a[5]} != {c[3], c[5]}:
        return None
    left, right = ({r['counted']: r['value'] for r in arr} for arr in (u, v))
    if left == right:
        return _TRUE, 'Har cheez ki ginti alag-alag milti hai.'
    if sorted(left.values()) == sorted(right.values()):
        return _FALSE, 'Dono cheezon ki ginti aapas mein badal gayi hai.'


def _clauses(q, b):
    """Recover a complete predicate only within its own condition and subject."""
    yield b
    # 'For ..., X and Y and Z.' Keep the explicit shared prefix and complete Z.
    if q.startswith('for ') and b.startswith('for ') and ' and ' in b:
        tail = b.rsplit(' and ', 1)[1].split()
        k = len(q.split())-len(tail)
        pre = q.split()[:k]
        if (2 <= k <= 6 and pre == b.split()[:k] and 'is' in tail
                and not _NEG.search(b) and not _SCALE.search(b) and not _SOFT.search(b)
                and 'is' in b.split()[k:-len(tail)]):
            yield ' '.join(pre+tail)
    # A comparison embedded in an explicit list using a shared subject.
    # No ambiguous coordination or opinion may supply the antecedent.
    m = re.fullmatch(r'(?:advantages|disadvantages|features|properties|characteristics|benefits|drawbacks)'
                     r' of ([\w@ -]+?) (?:are|include) that (they are|it is) (\w+ than [\w@ -]+?)'
                     r'(?: and (?:can|are|is|have|has) .+)?', b)
    if m and not re.search(r'\b(?:and|or|but|if|when|except|unless|not)\b', m[1]+' '+m[3]):
        yield ' '.join((m[1], m[2].split()[1], m[3]))
    if q.startswith('if ') and b.startswith('if ') and ' ; if ' in b:
        yield b.split(' ; if ', 1)[0]


def _compare(en, source, flow=None):
    if _HYP.search(source) or gyaan.REPORTED.search(source):
        return None
    view = source
    if '\f' in source and flow and len(source)-len(flow) < 150:
        # Retain both sides of an interrupted sentence, only for a known
        # running-head break. The actual witness is always the unmodified slice.
        if re.search(r'(?i)reprint\s+\d{4}[-–]\d{2}', source):
            view = flow
    q, b = _clean(en), _clean(view)
    if len(q.split()) < 2 or not b:
        return None
    if any(re.search(r'\d\s*[-–−+]\s*\d|[²³⁰¹⁴-⁹]', v) for v in (en, view)) and en.strip() != view.strip():
        return None
    if _SUSPICIOUS.search(en+' '+view) and _SPACE.sub(' ', en).strip().rstrip('.') != _SPACE.sub(' ', view).strip().rstrip('.'):
        return None
    # Case can change a unit, symbol, or entity (e.g. lower vs upper case).
    def symbols(t):
        return re.findall(r'(?<!\w)\d+(?:\.\d+)?\s*([a-zA-Z]{1,4})\b', t)
    if symbols(en) and symbols(view) and [v.lower() for v in symbols(en)] == [v.lower() for v in symbols(view)] and symbols(en) != symbols(view):
        return None
    if q in _head_variants(b):
        return _TRUE, 'Kitaab mein yahi baat in shabdon mein hai.'
    if re.search(r'[:()]', q+b):
        return None
    if '\f' in view or _VAGUE.search(b):
        return None
    counts = _counts(q, b)
    if counts:
        return counts
    for clause in _clauses(q, b):
        if ';' in clause:
            continue
        if (q.startswith('if ') and q.replace(' is opposite to ', ' is parallel-to ') == clause
                and ' is opposite to ' in q and not _NEG.search(clause)):
            return _FALSE, 'Ek hi shart mein disha saath ki hai, line mein ulti hai.'
        reason = _same_frame(q, clause)
        if reason:
            return _FALSE, reason


def _conflict(line, en):
    if gyaan.REPORTED.search(line) or gyaan.REPORTED.search(en) or _HYP.search(en):
        return 'Sawaal, misaal ya kisi aur ka vichaar ho sakta hai.'
    if not line.strip() or not en.strip():
        return 'Line ya English nahi mili.'
    if line.strip() == en.strip():
        return ''
    # A wrong translation can create a spurious reversal even when both
    # numbers are present. Retain order in addition to the figure set.
    def ordered(t):
        return re.findall(r'(?<![\w.])\d+(?:[.,]\d+)*(?![\w.])', gawah.saaf(t).rstrip('.'))
    left, right = ordered(line), ordered(en)
    if len(left) > 1 and Counter(left) == Counter(right) and left != right:
        return 'Line aur English mein ginti ka kram alag hai.'
    if re.search(r'(?i)\b(?:sirf|keval|hamesha|sada)\b', line) and not re.search(r'(?i)\b(?:only|just|alone|always|every|solely)\b', en):
        return 'Line ki zyada sakht shart English mein nahi mili.'
    if re.search(r'(?i)\b(?:only|always|solely)\b', en) and not re.search(r'(?i)\b(?:only|always|sirf|keval|hamesha|sada|hi|wahi|vahi|bas|akela|akeli|zaroor|har)\b', line):
        return 'English ki zyada sakht shart line mein nahi mili.'
    a, b = gawah.ank(line), gawah.ank(en)
    if a and b and {Decimal(x.replace(',', '')) for x in a} != {Decimal(x.replace(',', '')) for x in b}:
        return 'Line aur English ke ank alag hain.'
    if bool(_NEG.search(line) or re.search(r"(?i)\bna (?:bhi )?ho\b", line)) != bool(_NEG.search(en) or re.search(
            r'(?i)\b(?:unaffected|unchanged|independent of|irrespective of|unrelated to|unnecessary|irrespective|unavailable|absent|lacks?|fails? to|free of)\b', en)):
        return 'Line aur English mein nakaara jaana alag hai.'
    up = r'(?i)\b(?:badh\w*|barh\w*|ghat\w*|ghatt\w*|increase\w*|decrease\w*|rises?|falls?)\b'
    def way(s):
        return {1 if re.match(r'(?i)(?:badh|barh|increas|rise)', m) else -1 for m in re.findall(up, s)}
    a, b = way(line), way(en)
    if len(a) == len(b) == 1 and a != b:
        return 'Line aur English mein badhne aur ghatne ki disha alag hai.'
    return ''


def _omitted(book, en, line):
    """A reproducible *lexical* silence audit, never evidence of falsehood.
    Check the entire text including material outside the top three passages."""
    if not hasattr(book, 'all_terms'):
        book.all_terms = set(_terms(book.text)) | book.terms
        book.flat = _plain(book.text).casefold()
    aa = set(_terms(en))
    missing = aa-book.all_terms
    shared = set(_terms(line))
    dirs = {_stem(w) for w in _DIRECTION} | set(_REVERSE)
    expanded = set()
    for m in _ALIAS.finditer(en):
        if '@'+_KEYS[int(m.lastgroup[1:])] in book.all_terms:
            expanded.update(_terms(m[0]))
    for code, name in book.alias_keys(en):
        expanded.update(name)
        expanded.update(_terms(code))
    words = set()
    for word in re.findall(r'[A-Za-z]{3,}', en):
        stem = _stem(word.lower())
        if stem not in missing or stem in expanded or stem in dirs:
            continue
        if any(book.forms.get(k) for k in _variants(word)):
            continue
        if stem in book.flat:
            continue
        if len(stem) >= 8 and stem[:-2] in book.flat:
            continue
        if len(stem) >= 8 and any(t.startswith(stem[:-2]) for t in book.all_terms):
            continue
        if _SOFT.fullmatch(word) or _QUAL.fullmatch(word):
            continue
        if len(stem) >= 4 or word.isupper():
            words.add(word)
    return sorted(words), [w for w in sorted(words) if _stem(w.lower()) in shared]


def _result(n, v, who, quote, off, why):
    if not quote and v != _UNKNOWN:
        raise ValueError('No decision without a source')
    out = dict(n=n, faisla=v, kisne=who, saboot=quote, kahan=off, kyun=why)
    out['bhoomika'] = {_TRUE: 'samarthan', _FALSE: 'khandan', _NONE: 'sirf sandarbh', _UNKNOWN: 'faisla roka'}[v]
    if quote:
        flags = tathya.check(_plain(quote))
        if flags:
            out['shak'] = [f['key'] for f in flags]
            out['kyun'] += ' Kitaab par shak hai. Tathya ki jaanch karein. Faisla kitaab ke mutabik hai.'
    return out


def _uncertain(n, places, why, who='code'):
    p = places[0] if places else None
    result = _result(n, _UNKNOWN, who, p['vaakya'] if p else '', p['kahan'] if p else None, why)
    if re.match(r'^R[1-4] ', why):
        result['rok'] = int(why[1])
    return result


def _observation(en, p, book):
    """Bind a quantity in one sentence to a unique reading in the next.
    Require the example topic, the variable's case, its descriptive phrase
    and the unit. An alternative measurement makes this rule abstain."""
    claim = _plain(en)
    context = re.match(r'(?i)^(?:in|for|during) (?:the |this )?(.{2,60}?) '
                       r'(?:example|illustration|experiment|trial|demonstration)[, ]+', claim)
    if not context or _NEG.search(en) or _SOFT.search(en) or _SUSPICIOUS.search(en):
        return
    if any(rx.search(p['passage']) for rx in (_SOFT, _NEG, _SUSPICIOUS)):
        return
    topic = _terms(context[1])
    vicinity = book.text[max(0, p['start']-500):p['end']]
    if not topic or not set(topic) <= set(_terms(vicinity)):
        return
    value = r'(?P<value>\d+(?:\.\d+)?)\s*(?P<unit>[a-zA-Z]{1,6})\.?'
    join = r'(?i:(?:is|was)(?: (?:found|observed|measured|recorded|determined|reported) (?:to be|as))?|equals|measured|reads?)'
    q = re.fullmatch(r'(?P<desc>[^,;:.]{4,90}) '+join+' '+value, claim[context.end():])
    if not q or not _UNIT_LIKE.fullmatch(q['unit']):
        return
    desc = re.sub(r'(?i)^(?:the|a|an) ', '', q['desc'])
    var = re.findall(r'\b[A-Za-z]\b', desc)
    if len(var) != 1 or len(_terms(desc)) < 2 or desc not in _plain(p['vaakya']):
        return
    measured = r'\b'+re.escape(var[0])+' '+join+' '+value
    src = re.fullmatch(r'(?:(?i:in|during|for) [A-Za-z ]{1,50}, )?'+measured, _plain(p['paas']))
    if not src or q['unit'] != src['unit'] or len(gawah.ank(p['passage'])) != 1:
        return
    if len(re.findall(measured, _plain(book.text))) != 1:
        return
    if Decimal(q['value']) == Decimal(src['value']):
        return _TRUE, 'Is misaal mein isi maap ka yahi maan diya hai.'
    return _FALSE, (f"Misaal mein {var[0]} ka maan {src['value']} {src['unit']} hai. "
                    f"Line mein {q['value']} {q['unit']} hai.")


def _background(en, places):
    # For a missing term choose a sentence with nearby vocabulary, not a
    # bare question, page header or a pronoun without a referent.
    anchors = set(_terms(en))
    choices = []
    for i, p in enumerate(places):
        for offset, quote in ((p['kahan'], p['vaakya']), (p['paas_kahan'], p['paas'])):
            if not quote:
                continue
            common = anchors.intersection(_terms(quote))
            score = len(common)-i*.11
            score += .5*sum(_stem(w.lower()) in common for w in gawah.naam(en))
            score += .4*sum(_stem(w) in common for w in re.findall(r'\b[a-zA-Z]{5,}\b', en.lower()))
            if set(_terms(en)) and _terms(en)[-1] in common:
                score += .35
            score -= .45 if _START.search(quote) else 0
            score -= 1.1 if '?' in quote or '\f' in quote or quote.startswith(('(', 'Note ')) else 0
            score -= .6 if len(quote.split()) > 48 else 0
            if not gawah.ank(en) and gawah.ank(quote):
                score -= .7
            choices.append((score, quote, offset))
    _, quote, off = max(choices, key=lambda w:w[0])
    if (_START.search(quote) or re.match(r'(?i)^(?:but|and) they', quote)) and not quote.startswith(('These days', 'This year')):
        for p in places:
            if p['kahan'] == off and p['start'] < off:
                return p['passage'], p['start']
    return quote, off


def _code(row, book, places, missing, shared):
    n = row['n']
    en, line = _query(row)
    problem = _conflict(line, en) if row.get('en') else 'English nahi mili.'
    if problem:
        return _uncertain(n, places, ('R2 · ' if 'Sawaal' in problem else 'R3 · ')+problem)
    if not places:
        return _uncertain(n, places, 'R1 · Koi milta hua vaakya nahi mila. Bina uddharan faisla roka.')
    _source_info(book)
    signals = {}
    # Check competing word-for-word evidence, including evidence just below
    # the retrieval cutoff. Only a returned passage can license a verdict.
    seen = set()
    for p in places:
        for t, at in ((p['vaakya'], p['kahan']), (p['paas'], p['paas_kahan'])):
            if not t or at in seen or at in book.disallowed:
                continue
            seen.add(at)
            hit = _compare(en, t, book.flow.get(at))
            if hit:
                signals.setdefault(hit[0], (t, at, hit[1]))
        # An explicit worked example can bind an observed number in a
        # neighbouring sentence to the same variable. Never generalise it.
        if (p['paas'] and p['paas_kahan'] > p['kahan'] and not _HYP.search(p['passage'])
                and not {p['kahan'], p['paas_kahan']} & book.disallowed.keys()):
            hit = _observation(en, p, book)
            if hit:
                signals.setdefault(hit[0], (p['passage'], p['start'], hit[1]))
    if signals:
        if len(signals) > 1:
            hold = _uncertain(n, places, 'R4 · Kitaab mein vipreet saboot mile.')
            hold.update(saboot=signals[_TRUE][0], kahan=signals[_TRUE][1],
                        saath=dict(saboot=signals[_FALSE][0], kahan=signals[_FALSE][1]))
            return hold
        v, (s, k, why) = next(iter(signals.items()))
        if v == _FALSE:
            corroboration = _support(book, en)
            if corroboration is not None:
                a, b = corroboration
                hold = _uncertain(n, places, 'R4 · Doosri jagah isi baat ko samarthan mila. Akshar '+str(a)+'.')
                hold['saath'] = dict(saboot=book.text[a:b], kahan=a)
                return hold
        return _result(n, v, 'code', s, k, why)
    # Lexical silence is weak. Restrict to a specific missing term repeated in
    # both versions, with a related passage, and no competing direction/number.
    special = [w for w in shared if len(w) >= 5 or w.isupper()]
    if re.search(r'(?i)\b(?:not|no|only|never|always|than|rather|instead)\b', en):
        special = []
    # A replacement in a named role can be precisely the error. A name
    # absent from the chapter is not, by itself, a missing proposition.
    names = re.findall(r'\b[A-Z][a-z]{2,}\b', en)
    if (any(w in names for w in special)
            or re.search(r'\b(?:by|named|called|known as|credited to|belongs to)\s+[A-Z]', en)
            or re.match(r'^[A-Z][a-z]+ (?:\w+ed|\w+es|built|made|wrote|won|led|ran|gave|took)\b', en)):
        special = []
    if (special and line.casefold() != en.casefold() and (places[0]['score'] < .79 or len(missing) >= 2)
            and not _NEG.search(en) and not _SUSPICIOUS.search(en)
            and not re.search(r'(?i)\b(?:only|always|all|every|never|opposite|instead|rather|higher|lower|more|less|greater|earlier|later|first|last)\b', en)
            and not gawah.ank(en) and not any(_ALIAS.fullmatch(w) for w in special)
            and any(p['kahan'] not in book.disallowed for p in places)):
        safe = [dict(loc, paas='' if loc['paas_kahan'] in book.disallowed else loc['paas'])
                for loc in places if loc['kahan'] not in book.disallowed]
        p = _background(en, safe)
        return _result(n, _NONE, 'code', p[0], p[1],
                       'Poore paath mein '+', '.join(special)+' ka zikr nahi mila. Uddharan sirf paas ka sandarbh hai.')
    result = _uncertain(n, places, 'Seedhi pushti ya saaf khandan nahi mila. Reader ki zaroorat hai.')
    result['reader'] = True
    return result


def code_akela(row, kitaab):
    book = kitaab if isinstance(kitaab, Chapter) else Chapter(kitaab)
    places = book.search(row)
    miss, shared = _omitted(book, *_query(row))
    return _code(row, book, places, miss, shared)


# B. Offline reader. The packet is local. Only the strings in 'bhejo' may
# be sent to a reader. Never expose retrieval scores, answers or chapter paths.
_VOTES = {('haan', 'ulta'): _TRUE, ('ulta', 'haan'): _FALSE, (_NONE, _NONE): _NONE}
_READ = 'Use passages only. haan=supported, ulta=contradicted, nahi likha=neither. Copy decisive passage verbatim (nearest for neither).'
_MAX_WORDS = 250


def _questions(row, spans, paired=False):
    line = row['line'].strip()
    en = row['en'].strip()
    line = line+' / '+en if line != en else en
    raw = '\n'.join('['+str(i)+'] '+p['text'] for i, p in enumerate(spans, 1))
    if paired:
        return {'dono': f'{_READ}\nJudge separately. A = ({line})\nB = NOT(A)\n{raw}'}
    return {'seedha': f'{_READ}\nClaim ({line})\n{raw}',
            'ulta': f'{_READ}\nClaim NOT ({line})\n{raw}'}


def _words(questions):
    return sum(len(s.split()) for s in questions.values())


def _pack(row, places, book, paired):
    """Select whole witnessed sentences. Never truncate a condition, a
    negation or one half of a word just to fit the budget."""
    opts = []
    for p in places:
        a, b = p['kahan'], p['ant']
        choices = [None, (a, b)]
        if (a, b) != (p['start'], p['end']):
            choices.append((p['start'], p['end']))
        opts.append(choices)
    best = -1
    result = ([], {})
    terms = set(_terms(row['en']))
    for selections in itertools.product(*opts):
        if not any(selections):
            continue
        sections = []
        for a, b in sorted(x for x in selections if x):
            if sections and (a <= sections[-1][1] or not book.text[sections[-1][1]:a].strip()):
                sections[-1] = (sections[-1][0], max(sections[-1][1], b))
            else:
                sections.append((a, b))
        spans = [dict(kahan=a, text=book.text[a:b]) for a, b in sections]
        qs = _questions(row, spans, paired)
        count = _words(qs)
        if count > _MAX_WORDS:
            continue
        common = set().union(*[set(_terms(t['text'])) for t in spans]) & terms
        score = sum(book.w.get(t, 0) for t in sorted(common))
        for i, p in enumerate(places):
            main = any(a <= p['kahan'] and b >= p['ant'] for a, b in sections)
            both = any(a <= p['start'] and b >= p['end'] for a, b in sections)
            if main:
                score += (17, 4, 2)[i]
                if both and p['paas']:
                    need = _START.search(p['vaakya']) or p['vaakya'].rstrip().endswith('?') or _START.search(p['paas'])
                    score += (6 if need else 1)/(i+1)
        score -= count*.002
        if score > best:
            best = score
            result = spans, qs
    return result


def _freeze(packet):
    raw = {key: value for key, value in packet.items() if key != 'packet_sha256'}
    return _sha(json.dumps(raw, ensure_ascii=False, sort_keys=True, separators=(',', ':')))


def _inputs(rows):
    if not isinstance(rows, list):
        raise ValueError('Expected an array of lines')
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or type(row.get('n')) not in (str, int) or row['n'] in seen:
            raise ValueError('Each n must be a unique integer or string')
        seen.add(row['n'])
        if any(not isinstance(row.get(k), str) for k in ('line', 'en')):
            raise ValueError('Each line needs line and en strings')
        yield {k: row[k] for k in ('n', 'line', 'en')}


def poochho(lines, kitaab):
    """Prepare deterministic code decisions and strictly bounded reader input.
    No answer, benchmark label or optional field on an input line is read."""
    book = kitaab if isinstance(kitaab, Chapter) else Chapter(kitaab)
    digest = _sha(book.text)
    work = []
    for row in _inputs(lines):
        places = book.search(row)
        miss, shared = _omitted(book, *_query(row))
        code = _code(row, book, places, miss, shared)
        if code['saboot']:
            k = code['kahan']
            if book.text[k:k+len(code['saboot'])] != code['saboot']:
                raise ValueError('Invalid source offset')
        ref = 'sha256:'+digest
        if code['kahan'] is not None:
            ref += '#'+str(code['kahan'])
        item = dict(**row, code=code, daave=_claims(row['en'], ref), gayab=miss,
                  jagah=places, bhejo={}, ansh=[], shabd=0)
        if code.get('reader'):
            item['aliases'] = [sorted(name | set(_terms(code)) | {'~'+code})
                               for code, name in book.alias_keys(row['en']+' '+row['line'])]
            item['symbols'] = [code for code, name in book.alias_keys(row['en']+' '+row['line'])]
            support = _support(book, row['en'])
            item['samarthan'] = support[0] if support else None
            if support:
                item['pushti'] = dict(saboot=book.text[support[0]:support[1]], kahan=support[0])
            item['rok_sthaan'] = {str(k): book.disallowed[k] for p in places
                                  for k in (p['kahan'], p['paas_kahan']) if k in book.disallowed}
        work.append(item)
    pending = [r for r in work if r['code'].get('reader')]
    # When the unresolved batch exceeds half, a single question asks for a
    # pair of judgements on shared context. Count both judgements explicitly.
    for i, r in enumerate(pending):
        paired = i >= len(work)-len(pending)
        spans, prompts = _pack(r, r['jagah'], book, paired)
        if not prompts and not paired:
            spans, prompts = _pack(r, r['jagah'], book, True)
        r.update(ansh=spans, bhejo=prompts, shabd=_words(prompts))
        if not prompts:
            r['code'].pop('reader', None)
            r['code']['rok'] = 1
            r['code']['kyun'] = 'R1 · 250 shabdon mein poora vaakya nahi aaya. Faisla roka.'
    packet = dict(book_sha256=digest, akshar=len(book.text), rows=work,
                kharcha=dict(lines=len(work), code=sum(r['code']['faisla'] != _UNKNOWN for r in work),
                             sawaal=sum(len(r['bhejo']) for r in work),
                             raay=2*sum(bool(r['bhejo']) for r in work),
                             shabd=sum(r['shabd'] for r in work),
                             max_shabd=max([0]+[r['shabd'] for r in work])))
    packet['packet_sha256'] = _freeze(packet)
    return packet


def _validate(packet, text=None):
    # The locally created packet (not a copy supplied by the reader) is the
    # trust boundary. A checksum detects accidental edits, not a malicious
    # party able to replace both the file and its checksum.
    if packet.get('packet_sha256') != _freeze(packet):
        raise ValueError('Sawaal file badal gayi. Poochho dobara chalaayein.')
    if text is not None and _sha(text) != packet['book_sha256']:
        raise ValueError('Kitaab ka SHA badal gaya.')
    for r in packet['rows']:
        places = r['jagah']
        if len(places) > 3 or r['shabd'] > _MAX_WORDS or _words(r['bhejo']) != r['shabd']:
            raise ValueError('Bad prompt size')
        if r['bhejo'] and r['bhejo'] != _questions(r, r['ansh'], 'dono' in r['bhejo']):
            raise ValueError('Prompt and passages differ')
        for t in places:
            if (len(t['passage']) != t['end']-t['start'] or t['start'] < 0
                    or t['end'] > packet['akshar']):raise ValueError('Bad passage')
            if text is not None and text[t['start']:t['end']] != t['passage']:
                raise ValueError('Chapter and passage differ')
        for witness in (r.get('pushti'), r['code'].get('saath')):
            if witness:
                k = witness['kahan']
                u = witness['saboot']
                if (not u or k < 0 or k+len(u) > packet['akshar']
                        or (text is not None and text[k:k+len(u)] != u)):
                    raise ValueError('Bad corroborating source')
        check = r['ansh'][:]
        if r['code']['saboot']:
            check.append({'kahan': r['code']['kahan'], 'text': r['code']['saboot']})
        for p in check:
            k = p['kahan']
            if text is not None and text[k:k+len(p['text'])] != p['text']:
                raise ValueError('Invalid source')
            if not p['text'] or k < 0 or k+len(p['text']) > packet['akshar']:
                raise ValueError('Bad quote')
            present = False
            for t in places:
                a = max(t['start'], k)
                b = min(t['end'], k+len(p['text']))
                if a < b:
                    if t['passage'][a-t['start']:b-t['start']] != p['text'][a-k:b-k]:
                        raise ValueError('Source and quote differ')
                    present = True
            if not present:
                raise ValueError('No original passage')


# Source vetoes are intentionally independent of the reader's vocabulary.
# These checks seek a concrete mismatch, never a minimum similarity score.
_OPTION = re.compile(r'(?im)^\s*(?:\([a-hivx]{1,4}\)|[a-h][.)]|\d+[.)])\s+')
_EXERCISE = re.compile(r'(?i)\b(?:choose|select|tick|mark (?:the|as|each|whether|true)|pick|which of|true or false|state whether|'
                       r'correct option|multiple choice|exercises?|answer the following|wrong alternative)\b')
_ATTRIBUTED = re.compile(r"(?i)\b(?:myth|misconception|used to think|once held|in .{1,30} view|(?:believ(?:es?|ed)|thinks?|thought|"
                         r"claim(?:s|ed)?|argu(?:es?|ed)|assum(?:es?|ed)|supposed|said|says|suggest(?:s|ed)|rumou?red)"
                         r"(?= (?:that|to be|to have|the|it|they|he|she)\b|[,:]))")
_REBUTTED = re.compile(r"(?i)\b(?:incorrect|not (?:true|correct|so|valid|the case)|mistaken|wrong|untrue|"
                       r"false|rejected|refuted|disproved|debunked|contrary|actually|in fact|mistake|"
                       r"later (?:evidence|work|studies) (?:showed|revealed)|instead|however|but in reality)\b")


def _source_issue(sentence, preceding='', following=''):
    """Return a reason only for a non-assertion or a disowned assertion."""
    s = _plain(sentence)
    outside = re.sub(r'\([^()]*\?\)', '', s).strip()
    if re.search(r'''\?[”"'’)]*$''', outside) or re.match(r'(?i)^(?:consider the question|choose the|state whether|true or false)', outside):
        return 'Yeh sawaal hai.'
    if (_EXERCISE.search(s) and re.search(r'(?i)(?:^|[.:?]\s+)\([a-hivx]{1,4}\)\s', s)):
        return 'Yeh abhyas ka vikalp hai.'
    if _OPTION.match(s):
        before = _plain(preceding[-550:])
        if _EXERCISE.search(before) or before.endswith('?') or re.search(r'(?i)\[\s*ans\b', following):
            return 'Yeh abhyas ka vikalp hai.'
    if _EXERCISE.search(s) and _OPTION.search(sentence) and '?' in sentence:
        return 'Sawaal ke vikalp ko kitaab ka daava nahi maana.'
    if re.search(r'(?i)\b(?:myth|misconception|mistakenly|it is (?:false|incorrect) that|wrongly believed|do not say that)\b', s):
        return 'Kitaab is baat ko galat dhaarna batati hai.'
    if re.match(r'(?i)^(?:but )?(?:this|that|it|this (?:view|claim|belief|idea)) (?:is|was|proved to be) '
                r'(?:wrong|false|mistaken|untrue|incorrect|not (?:true|correct|so))\b', _plain(following)):
        return 'Is daave ko agle vaakya mein kaata gaya hai.'
    if _ATTRIBUTED.search(s) and _REBUTTED.search(s+' '+_plain(following[:380])):
        return 'Yeh raay hai jise kitaab ne aage kaata hai.'
    if re.match(r'(?i)^(?:suppose|imagine|assume for a moment|what if)\b', s):
        return 'Yeh maani hui sthiti hai, kitaab ka daava nahi.'
    return ''


def _source_info(book):
    if hasattr(book, 'assertions'):
        return
    book.disallowed = {}
    book.assertions = defaultdict(list)
    for a, b, _ in book.rows:
        s = book.text[a:b]
        problem = _source_issue(s, book.text[max(0, a-550):a], book.text[b:b+380])
        if problem:
            book.disallowed[a] = problem
        else:
            book.assertions[_clean(s)].append((a, b))


def _support(book, en):
    # An assertion has to be a complete proposition. In particular the text
    # inside "it is false that ..." or an option is not direct support.
    _source_info(book)
    target = _clean(en)
    if not target:
        return None
    if target in book.assertions:
        return book.assertions[target][0]
    if len(target.split()) < 3:
        return None
    for t, positions in book.assertions.items():
        if (t in ('in fact '+target, 'indeed '+target, 'actually '+target)
                or t.startswith((target+' ; ', target+' and ', target+' but ', target+' . '))
                or t.endswith((' ; '+target, ' and '+target, ' but '+target))
                or t.endswith(' confirms that '+target) or t.endswith(' shows that '+target)):
            if not _NEG.search(t[:t.find(target)]):
                return positions[0]
    return None


def _match_quote(quote, row):
    """Require an unambiguous verbatim span. Restore whitespace and its full
    context. A fragment cannot omit a denial or a changed numerical value."""
    if not isinstance(quote, str) or not quote.strip() or len(quote) > 10000:
        return None
    compact = ' '.join(quote.split())
    pattern = r'(?<!\w)'+r'\s+'.join(map(re.escape, compact.split()))+r'(?!\w)'
    choices = {}
    for window in row['ansh']:
        for m in re.finditer(pattern, window['text']):
            raw, origin = window['text'], window['kahan']
            a, b = m.start()+origin, m.end()+origin
            spans = set()
            for place in row['jagah']:
                for k, x in ((place['kahan'], place['vaakya']), (place['paas_kahan'], place['paas'])):
                    if x and k < b and k+len(x) > a:
                        spans.add((k, k+len(x)))
            if not spans:
                continue
            lo, hi = min(u for u, v in spans), max(v for u, v in spans)
            if lo < origin or hi > origin+len(raw):
                continue
            full = raw[lo-origin:hi-origin]
            if (re.search(r'\d[.,]$', raw[:m.start()]) and compact[0].isdecimal()
                    or compact[-1].isdecimal() and re.match(r'[.,]\d', raw[m.end():])):
                continue
            if compact.rstrip('.') != ' '.join(full.split()).rstrip('.'):
                if len(compact.split()) < 2:
                    continue
                before, after = raw[lo-origin:m.start()], raw[m.end():hi-origin]
                if (_NEG.search(before) or re.match(r'(?i)^\W*(?:except|unless|but not|only if|if|when|provided that|while)\b', after)
                        or re.search(r'(?i)\b(?:false|myth|untrue|misconception)\b', before)):
                    continue
            choices[(a, b)] = (full, lo, sorted(spans), raw[m.start():m.end()])
    if not choices:
        return None
    if len(choices) > 1:
        # An identical complete assertion may recur. Preserve the position
        # of a real assertion, not the same string inside a rejected opinion.
        valid = [x for x in choices.values()
                 if not any(str(k) in row.get('rok_sthaan', {}) for k, _ in x[2])]
        if valid and len({x[0] for x in valid}) == 1:
            return min(valid, key=lambda x:x[1])
        return None
    return next(iter(choices.values()))


_UNIT_WORD = re.compile(r'(?<![\w.])[+-]?\d+(?:[.,]\d+)?[ \t\r\n]*(%|°[A-Za-z]|[A-Za-zµμ]+(?:/[A-Za-z]+)?)(?!\w)')
_UNIT_LIKE = re.compile(r'^(?:%|°[A-Za-z]|[A-Za-zµμ]{1,2}|[kcmnuµμMGT]?(?:mol|Hz|Pa|min|hr|[mgslL]|[A-Z])'
                        r'|[A-Za-z]+/[A-Za-z]+|(?:kilo|milli|centi|micro)?(?:metre|meter|gram|litre|liter|second)s?'
                        r'|bar|atm|degrees?|minutes?|hours?|days?|months?|years?|tonnes?|rupees?|dollars?|percent)$')


def _units(t):
    result = set()
    t = re.sub(r'(?i)\bper\s?cent\b', '%', _plain(t))      # "75 percent", "74 per cent" and "75%" are one unit
    for u in _UNIT_WORD.findall(t):
        if u.lower() in _FILL or u.lower() in ('is', 'by', 'at', 'up', 'as', 'if'):
            continue
        if _UNIT_LIKE.fullmatch(u):
            result.add(u.rstrip('s') if len(u) > 4 else u)
    return result


def _condition(t):
    """Compare a stated premise, not an outcome or a swapped actor."""
    s = _plain(t).lower().strip(' .')
    m = re.search(r'\b(?:if|whenever|when|unless|provided that|under)\s+([^,;.]{2,90})(?:[,;.]|$)', s)
    if not m:
        return '', set()
    marker = m[0].lstrip().split()[0]
    return marker, set(_terms(m[1]))


def _modal_only(en, quote):
    # An unqualified positive is not a counterexample to "only" or "always".
    mods = r'\b(?:only|also|always|generally|usually|often|sometimes|may|can|might|possibly|just|even)\b'
    def bare(s):
        return tuple(_stem(w) for w in re.sub(mods, '', _clean(s)).split())
    return (bool(re.search(mods, _clean(en)+' '+_clean(quote)))
            and bare(en) == bare(quote))


def _anchors(text):
    return {w for w in _terms(text) if not w.startswith('#') and not _NUMBER.fullmatch(w)}


def _different(row, quote, verdict):
    """Reject a demonstrably different referent, condition or unit. There is
    deliberately no demand for a lexical antonym, nor a percent-overlap bar."""
    en = row['en']
    a, b = _anchors(en) | _anchors(row['line']), _anchors(quote)
    for code, group in zip(row.get('symbols', []),row.get('aliases', [])):
        pattern = r'(?<!\w)'+re.escape(code)+r'(?!\w)'
        if re.search(pattern, _plain(quote)):
            b.add('~'+code)
        if a.intersection(group) or re.search(pattern, _plain(en)):
            a.update(group)
    for word in re.findall(r'[a-zA-Z]{4,}',en.lower()):
        if word not in _FILL:
            a.update(_variants(word))
    for word in re.findall(r'[a-zA-Z]{4,}',quote.lower()):
        if word not in _FILL:
            b.update(_variants(word))
    if not a & b:
        return 'Daave aur uddharan mein ek bhi saajha vishay ya uska sanket nahi mila.'
    if verdict == _NONE:
        return ''
    ua, ub = _units(en), _units(quote)
    if ua and ub and ua.isdisjoint(ub):
        return 'Maap ki ikai alag hai.'
    # Same numerical unit may still measure a different dimension. Only
    # compare explicit dimension labels, not the value of the measurement.
    dimension = r'(?i)\b(long|wide|high|tall|deep|thick)\b'
    if ua and ub:
        def dims(t):
            return {w.lower().replace('tall','high') for w in re.findall(dimension, t)}
        x, y = dims(en), dims(quote)
        if x and y and x.isdisjoint(y):
            return 'Ek hi ikai se alag maap diye gaye hain.'
    # A date representing the setting is not a claimed event date.
    time = r'(?i)\b(?:in|during|throughout|for) (?:the )?((?:19|20)\d{2}|winter|summer|spring|autumn)\b'
    years = {x.lower() for x in re.findall(time, en)}
    years_in_book = {x.lower() for x in re.findall(time, quote)}
    if years and years_in_book and years.isdisjoint(years_in_book) and (
            re.match(time, en) or re.match(time, quote) or any(k.isalpha() for k in years)):
        return 'Daave aur uddharan ke samay alag hain.'
    # Temperatures or pressures used as premises must be held fixed.
    def setting(t):
        return {(v, u) for v, u in re.findall(
            r'(?i)\b(?:at|under|heated to|cooled to)\s+([+-]?\d+(?:\.\d+)?)\s*'
            r'(°[CF]|K|[kM]?Pa|bar|atm|degrees?)\b', _plain(t))}
    xa, xb = setting(en), setting(quote)
    if xa and xb and xa.isdisjoint(xb) and re.search(r'(?i)\b(?:when|if|under|heated|cooled)\b', en+' '+quote):
        return 'Maap ki sthiti alag hai.'
    (ma, ca), (mb, cb) = _condition(en), _condition(quote)
    if ca and cb and ma == mb and not (ca <= b or cb <= a):
        if ((len(ca-cb) == len(cb-ca) == 1 and ma in ('if', 'when', 'whenever', 'unless', 'under')) or
                any(_REVERSE.get(x, set()) & (cb-ca) for x in ca-cb)):
            return 'Kitaab mein shart alag hai.'
    # Distinct identifiers name different members of an otherwise similar
    # series. Don't confuse the actor or direction being tested with an ID.
    def labels(t):
        return re.findall(r'\b([A-Za-z]{2,})\s+([A-Z]|[IVX]{2,5}|\d+)\b', _plain(t))
    for name, tag in labels(en):
        other = {v for word, v in labels(quote) if name.lower() == word.lower()}
        if (name.lower() not in _FILL and other and tag not in other
                and (not tag.isdecimal() or name.lower() in ('unit','item','group','type','region','class',
                     'sample','model','case','trial','series','subject','route','site','room','batch'))
                and name.lower() not in ('chapter','section','figure','table')
                and not re.search(r'(?i)\b(?:named|called|designated|labelled|identifier|means|denoted)\b', en)):
            return 'Alag pehchaan waali vastu ka uddharan hai.'
    # Two different subjects sharing only a predicate or its quantity.
    def subject(t):
        m = re.match(r'(?i)^(?:the |a |an )?([\w-]+(?: [\w-]+){0,3}?) '
                     r'(?:is|was|has|had|are|were|can|will|does|weighs|costs|contains|holds|'
                     r'changes|stays|remains|turns|falls|rises|moves|travels|flows|runs|opens|closes|reads|spins|glows)\b',
                     _plain(t))
        return m[1].split() if m else []
    first, second = subject(en), subject(quote)
    l, r = _anchors(' '.join(first)), _anchors(' '.join(second))
    # A different value in the named actor slot is the point of the test.
    # Keep the shared work or role as the anchor, not the competing names.
    def role(t):
        m = re.match(r'^(?:[A-Z][\w-]* ){1,4}(?:(?:is|was) (?:the |an? )?\w+ of |'
                     r'(?:has|had|have|was|is) (?:\w+ed|\w+en|made|built|led) )(.+)', _plain(t))
        return _anchors(m[1]) if m else set()
    same_role = role(en) & role(quote)
    if first and second and l and r and not same_role:
        if (len(first) == len(second) == 2 and first[-1].lower() == second[-1].lower()
                and l-r and r-l and not (l-r) & b and not (r-l) & a
                and not re.search(r'(?i)\b(?:than|rather than|instead of)\b', en)):
            return 'Uddharan ek alag visheshan waali vastu par hai.'
        if l.isdisjoint(r) and not (l & b or r & a):
            if not any(l.intersection(group) and r.intersection(group) for group in row.get('aliases', [])):
                return 'Dono vaakyon ka vishay alag hai.'
    if verdict == _FALSE and _modal_only(en, quote):
        return 'Kitaab ne sirf sambhaavna ya alag daayra diya hai, daave ka apvaad nahi.'
    return ''


def _merge_one(r, answer, text=None):
    n = r['n']
    if not r['bhejo']:
        return r['code'].copy()

    def skip(code, why):
        result = _uncertain(n, r['jagah'], f'R{code} · '+why, 'code+AI')
        result['rok'] = code
        return result

    if not isinstance(answer, dict):
        return skip(1, 'Dono pramaanit jawaab nahi mile ya n do baar aaya.')
    first, second = answer.get('seedha'), answer.get('ulta')
    if not all(isinstance(x, dict) and isinstance(x.get('faisla'), str) for x in (first, second)):
        return skip(1, 'Jawaab ka roop adhura hai.')
    key = first['faisla'], second['faisla']
    if key not in _VOTES:
        return skip(1, 'Seedhe aur ulte jawaab ki maanya jodi nahi mili.')
    verdict = _VOTES[key]
    witnesses = []
    for field in ['saboot'] + (['saath'] if 'saath' in first or 'saath' in second else []):
        a, b = (_match_quote(x.get(field), r) for x in (first, second))
        if not a or not b:
            return skip(1, 'Bheje paath mein wahi poore, bina kaate shabd nahi mile.')
        if a != b:
            return skip(1, 'Dono ne ek hi mool ansh nahi diya.')
        quote, pos, spans, _ = a
        if text is not None and text[pos:pos+len(quote)] != quote:
            return skip(1, 'Mool paath se uddharan nahi mila.')
        if any(not (p+len(s) <= pos or pos+len(quote) <= p) for s, p in witnesses):
            return skip(1, 'Do alag anshon ki jagah ek hi hissa dohraaya gaya.')
        if verdict != _NONE:
            problems = [r.get('rok_sthaan', {}).get(str(k)) or
                        _source_issue(quote[k-pos:e-pos], text[max(0,k-550):k] if text else '',
                                      text[e:e+380] if text else '') for k, e in spans]
            if any(problems):
                # A lead-in question may be quoted with its explicit answer.
                if not (len(problems) > 1 and not problems[-1] and
                        all(not t or t == 'Yeh sawaal hai.' for t in problems)):
                    return skip(2, next(x for x in problems if x))
        witnesses.append((quote, pos))
    # If "it/they" supplies the only subject, carry the actual preceding
    # sentence as a second witness, solely if it was part of this prompt.
    if verdict != _NONE and len(witnesses) == 1 and _START.search(_plain(witnesses[0][0])):
        pos = witnesses[0][1]
        for loc in r['jagah']:
            pairs = [(loc['kahan'],loc['vaakya']), (loc['paas_kahan'],loc['paas'])]
            for k, sent in pairs:
                if not sent or k >= pos or str(k) in r.get('rok_sthaan', {}):
                    continue
                if not any(k2 == pos for k2, _ in pairs):
                    continue
                if not any(w['kahan'] <= k and w['kahan']+len(w['text']) >= pos
                           and not w['text'][k+len(sent)-w['kahan']:pos-w['kahan']].strip()
                           for w in r['ansh']):
                    continue
                if not _anchors(r['en']) & _anchors(witnesses[0][0]) and _anchors(r['en']) & _anchors(sent):
                    witnesses.append((sent,k))
                    break
            if len(witnesses) > 1:
                break
    evidence = ' '.join(q for q, _ in witnesses)
    reason = _different(r, evidence, verdict)
    if reason:
        return skip(3, reason)
    if verdict == _NONE:
        if not r['gayab'] or (r['jagah'][0]['score'] >= .79 and len(r['gayab']) < 2):
            return skip(3, 'Teen jagahon ki chuppi se poore chapter mein vishay ki kami pakki nahi hui.')
        why = 'Dono ko zikr nahi mila. Poore paath mein '+', '.join(r['gayab'])+' bhi nahi mila. Uddharan sirf sandarbh hai.'
    else:
        if verdict == _FALSE and r.get('samarthan') is not None:
            held = skip(4, 'Kitaab mein daava seedha bhi mila. Akshar '+str(r['samarthan'])+'.')
            held.update(r['pushti'])
            return held
        why = ('Dono jawaab mool baat ko isi uddharan se sahi batate hain.' if verdict == _TRUE else
               'Seedhe par ulta aur ulte par haan mila. Dono ka mool uddharan ek hai.')
    quote, pos = witnesses[0]
    out = _result(n, verdict, 'code+AI', quote, pos, why)
    if len(witnesses) > 1:
        extra, k = witnesses[1]
        out['saath'] = dict(saboot=extra, kahan=k)
        flags = tathya.check(_plain(extra))
        if flags:
            out.setdefault('shak', []).extend(f['key'] for f in flags)
            out['kyun'] += ' Doosre uddharan mein kitaab par shak hai.'
    return out


def milao(packet, jawab, kitaab=None):
    """Validate both votes independently. CLI also reopens the full book.
    In memory the caller may retain the original, sealed search packet."""
    text = kitaab.text if isinstance(kitaab, Chapter) else kitaab
    _validate(packet, text)
    if not isinstance(jawab, list):
        raise ValueError('Expected an answer array')
    grouped = defaultdict(list)
    for reply in jawab:
        if isinstance(reply, dict) and type(reply.get('n')) in (int, str):
            grouped[reply['n']].append(reply)
    return [_merge_one(r, grouped[r['n']][0] if len(grouped[r['n']]) == 1 else None, text) for r in packet['rows']]


def _read(path):
    return Path(path).read_bytes().decode('utf-8')


def _load(path):
    def pairs(items):
        d = dict(items)
        if len(d) != len(items):
            raise ValueError('Duplicate JSON field')
        return d
    return json.loads(_read(path).removeprefix('\ufeff'), object_pairs_hook=pairs)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('op', choices=('poochho', 'milao'))
    parser.add_argument('first', type=Path)
    parser.add_argument('second', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args(argv)
    if args.out.resolve() in (args.first.resolve(), args.second.resolve()):
        parser.error('Output must differ from both inputs')
    try:
        if args.op == 'poochho':
            result = poochho(_load(args.first), _read(args.second))
            result['book_file'] = os.path.relpath(args.second.resolve(), args.out.resolve().parent)
            result['packet_sha256'] = _freeze(result)
        else:
            packet = _load(args.first)
            if packet.get('packet_sha256') != _freeze(packet):
                raise ValueError('Local packet badla hai')
            book = (args.first.resolve().parent/packet['book_file']).resolve()
            if book == args.out.resolve():
                raise ValueError('Kitaab ko overwrite nahi kar sakte')
            if not book.is_file():
                raise ValueError('Mool kitaab ko pehle waali jagah rakhein')
            result = milao(packet, _load(args.second), _read(book))
        args.out.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
