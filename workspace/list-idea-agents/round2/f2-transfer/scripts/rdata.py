"""Minimal reader for R .rda/.RData files (XDR serialization v2/v3), enough for data frames of
logical/integer/double/character/factor columns. numpy only. Reads data; executes nothing."""
import gzip, struct
import numpy as np

NILVALUE, SYM, LIST, CLO, ENV, PROM, LANG, CHAR, LGL, INT, REAL, CPLX, STR, VEC = 254, 1, 2, 3, 4, 5, 6, 9, 10, 13, 14, 15, 16, 19
REF, GLOBALENV, EMPTYENV, BASEENV, MISSINGARG, BASENAMESPACE, UNBOUND = 255, 253, 242, 241, 251, 247, 252


class R:
    def __init__(self, b):
        self.b, self.p, self.refs = b, 0, []

    def i(self):
        v = struct.unpack('>i', self.b[self.p:self.p + 4])[0]; self.p += 4; return v

    def item(self):
        fl = self.i()
        t, has_attr, has_tag = fl & 0xFF, bool(fl & (1 << 9)), bool(fl & (1 << 10))
        if t in (NILVALUE, GLOBALENV, EMPTYENV, BASEENV, MISSINGARG, BASENAMESPACE, UNBOUND):
            return None
        if t == REF:
            idx = fl >> 8
            if idx == 0:
                idx = self.i()
            return self.refs[idx - 1]
        if t == SYM:
            s = self.item(); self.refs.append(('sym', s)); return ('sym', s)
        if t == CHAR:
            n = self.i()
            if n == -1:
                return None
            s = self.b[self.p:self.p + n].decode('utf-8', 'replace'); self.p += n; return s
        if t in (LIST, LANG):
            out = []
            while True:
                attr = self.item() if has_attr else None
                tag = self.item() if has_tag else None
                car = self.item()
                out.append((tag[1] if isinstance(tag, tuple) else tag, car))
                fl = self.i(); t2 = fl & 0xFF
                if t2 == NILVALUE:
                    break
                if t2 not in (LIST, LANG):
                    raise ValueError(f'pairlist cdr type {t2}')
                has_attr, has_tag = bool(fl & (1 << 9)), bool(fl & (1 << 10))
            return {'pairlist': out}
        if t in (LGL, INT, REAL, STR, VEC, CPLX):
            n = self.i()
            if n == -1:
                n = (self.i() << 32) + self.i()
            if t in (LGL, INT):
                v = np.frombuffer(self.b, '>i4', n, self.p).astype(float); self.p += 4 * n
                v[v == -2147483648] = np.nan
            elif t == REAL:
                v = np.frombuffer(self.b, '>f8', n, self.p).astype(float); self.p += 8 * n
            elif t == CPLX:
                v = np.frombuffer(self.b, '>f8', 2 * n, self.p); self.p += 16 * n
            else:
                v = [self.item() for _ in range(n)]
            attr = self.item() if has_attr else None
            return {'type': t, 'v': v, 'attr': dict(attr['pairlist']) if attr else {}}
        if t == ENV:
            locked = self.i(); env = {}
            self.refs.append(env)
            env['enclos'] = self.item(); env['frame'] = self.item(); env['hashtab'] = self.item(); env['attr'] = self.item()
            return env
        raise ValueError(f'unsupported SEXP type {t} at {self.p}')


def load(path):
    b = open(path, 'rb').read()
    if b[:2] == b'\x1f\x8b':
        b = gzip.decompress(b)
    assert b[:5] in (b'RDX2\n', b'RDX3\n'), b[:5]
    r = R(b); r.p = 5
    assert b[r.p:r.p + 2] == b'X\n'; r.p += 2
    ver = r.i(); r.i(); r.i()
    if ver == 3:
        n = r.i(); r.p += n
    top = r.item()
    out = {}
    for name, obj in top['pairlist']:
        out[name] = to_frame(obj)
    return out


def to_frame(obj):
    names = obj['attr'].get('names')
    cols = {}
    for nm, col in zip(names['v'], obj['v']):
        v = col['v']
        lev = col['attr'].get('levels')
        if lev is not None:
            labs = np.array(lev['v'], dtype=object)
            vv = np.array([labs[int(x) - 1] if x == x else None for x in v], dtype=object)
            cols[nm] = vv
        elif isinstance(v, list):
            cols[nm] = np.array(v, dtype=object)
        else:
            cols[nm] = v
    return cols
