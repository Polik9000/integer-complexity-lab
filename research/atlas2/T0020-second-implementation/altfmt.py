"""Parser for Altman's text format of low-defect pairs, e.g.
   2((3)3^_+1)((8((2)3^_+1))3^_+1) : 16
   grammar:  expr := factor+ ;  factor := NUMBER | '(' expr ')' [ '3^_+' NUMBER ]
   '(' f ')3^_+c' means f*x + c with a fresh variable x; juxtaposition is product.
Strict recursive-descent parser (no eval); returns a canonical ldp tree."""
import ldp

def parse_expr(s, i):
    label = 1
    children = []
    start = i
    while i < len(s) and s[i] != ')':
        if s[i].isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            label *= int(s[i:j]); i = j
        elif s[i] == '(':
            sub, i = parse_expr(s, i + 1)
            if i >= len(s) or s[i] != ')':
                raise ValueError('expected ) at %d in %r' % (i, s))
            i += 1
            if s.startswith('3^_+', i):
                i += 4
                j = i
                while j < len(s) and s[j].isdigit():
                    j += 1
                if j == i:
                    raise ValueError('expected constant at %d in %r' % (i, s))
                c = int(s[i:j]); i = j
                if c <= 0:
                    raise ValueError('nonpositive constant')
                children.append((c, sub))
            else:
                # parenthesised product: merge
                label *= sub[0]
                children.extend(sub[1])
        else:
            raise ValueError('bad char %r at %d in %r' % (s[i], i, s))
    if i == start:
        raise ValueError('empty expression at %d in %r' % (i, s))
    return ldp.mk(label, children), i

def parse_tree(s):
    s = s.strip()
    t, i = parse_expr(s, 0)
    if i != len(s):
        raise ValueError('trailing input at %d in %r' % (i, s))
    return t

def parse_line(line):
    e, c = line.rsplit(':', 1)
    return parse_tree(e), int(c)

def load(path):
    out = {}
    for line in open(path):
        if line.strip():
            t, C = parse_line(line)
            if t in out:
                raise ValueError('duplicate tree %r' % line)
            out[t] = C
    return out
