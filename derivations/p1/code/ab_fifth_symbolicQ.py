"""Stage 5, attempt at symbolic Q (not completed: the H, Phi step did not finish within an hour).
Usage: python ab_fifth_symbolicQ.py [Q]; with rational Q it reproduces ab_fifth_symbolic.py.
Stage 5, symbolic Q. Same pipeline as ab_fifth_symbolic.py, but Q and l both symbolic.
Radicals are kept as symbols: sig = sqrt(S2) (S2 = eps^2 coefficient of s1^2) and
rho = sqrt(l^2+Q^2-1); every coefficient is reduced modulo sig^2 = S2, rho^2 = l^2+Q^2-1.
No sympy.series anywhere: all expansions are truncated power series built by hand."""
import sympy as sp, time, sys
t0 = time.time()
def log(*a): print(f'[{time.time()-t0:8.1f}s]', *a, flush=True)
c, l, Q = sp.symbols('c l Q', positive=True)
if len(sys.argv) > 1: Q = sp.sympify(sys.argv[1])
sig, rho = sp.symbols('sigma rho', positive=True)
P_rho = l**2 + Q**2 - 1
S2 = None
def red(x):
    x = sp.expand(x)
    if not x.has(sig) and not x.has(rho): return sp.cancel(x)
    p = sp.Poly(x, sig, rho); out = 0
    for (i, j), v in p.terms():
        out += v * sig**(i % 2) * S2**(i // 2) * rho**(j % 2) * P_rho**(j // 2)
    p = sp.Poly(sp.expand(out), sig, rho)
    return sum(sp.cancel(v) * sig**i * rho**j for (i, j), v in p.terms())
def conj_inv(x):
    """1/x for x in Q(l,Q)[sig,rho]."""
    x = red(x)
    if not x.has(sig) and not x.has(rho): return sp.cancel(1 / x)
    xs = x.subs(sig, -sig); N1 = red(x * xs)
    N1r = N1.subs(rho, -rho); N2 = red(N1 * N1r)
    assert not N2.has(sig) and not N2.has(rho), N2
    return red(xs * N1r / N2)

class TS:
    IMAX = 2
    JMAX = staticmethod(lambda i: 5 - i)
    simp = staticmethod(lambda v: sp.cancel(sp.expand(v)))
    def __init__(s, d=None):
        s.d = {}
        for (i, j), v in (d or {}).items():
            if i <= s.IMAX and j <= s.JMAX(i):
                v = s.simp(v)
                if v != 0: s.d[(i, j)] = v
    def new(s, d): return type(s)(d)
    def const(s, v): return s.new({(0, 0): v})
    def __add__(s, o):
        o = o if isinstance(o, TS) else s.const(o)
        d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return s.new(d)
    __radd__ = __add__
    def __neg__(s): return s.new({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-(o if isinstance(o, TS) else s.const(o)))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, TS): return s.new({k: v * o for k, v in s.d.items()})
        d = {}
        for (i, j), v in s.d.items():
            for (i2, j2), v2 in o.d.items():
                if i + i2 <= s.IMAX and j + j2 <= s.JMAX(i + i2):
                    d[(i + i2, j + j2)] = d.get((i + i2, j + j2), 0) + v * v2
        return s.new(d)
    __rmul__ = __mul__
    def shift(s, m): return s.new({(i, j + m): v for (i, j), v in s.d.items()})
    def lead(s): return s.d.get((0, 0), 0)
    def ainv(s, a): return sp.cancel(1 / a)
    def inv(s):
        a = s.lead(); ia = s.ainv(a)
        delta = s * ia - 1
        out = s.const(1); p = s.const(1)
        for n in range(1, 8):
            p = p * (-delta); out = out + p
        return out * ia
    def pw(s, al, sqrt_a):
        a = s.lead(); delta = s * s.ainv(a) - 1
        out = s.const(1); p = s.const(1)
        for n in range(1, 8):
            p = p * delta; out = out + p * sp.binomial(al, n)
        return out * sqrt_a

class ES(TS):           # eps-only series to eps^4, coefficients in Q(l,Q)[sig,rho]
    IMAX = 4
    JMAX = staticmethod(lambda i: 0)
    simp = staticmethod(lambda v: red(v))
    def ainv(s, a): return conj_inv(a)
    def c(s, k): return s.d.get((k, 0), 0)


t, sP = sp.symbols('t s', positive=True)
SYMQ = not isinstance(Q, sp.Rational)
e = sp.Integer(1)
EPS = ES({(1, 0): 1})
# ---- balance in (l, Q): rational, no radicals
m1 = ES()
Fp = sp.cancel(Q**2 / (l + 1) - 1)
for it in range(6):
    g = (EPS * e - m1 * Q) * (m1 + (l + 1)).inv()
    m1 = m1 - ((EPS * e - g) * (g + Q) - m1) * (1 / Fp)
g = (EPS * e - m1 * Q) * (m1 + (l + 1)).inv()
assert all(v == 0 for v in ((EPS * e - g) * (g + Q) - m1).d.values())
log('balance: m1_1 =', sp.factor(m1.c(1)))
s1sq = m1 * m1 - EPS * EPS * e**2 + EPS * g * (2 * e)
s2sq = (g * Q) * (-2) + (1 - Q**2)
# ---- fields (no radicals), series in eps (<=2) and r
FS = TS
def F_eps(x):  # ES (radical-free) -> TS
    return TS({(k, 0): x.c(k) for k in range(3)})
m1F, gF, S1SQ, S2SQ = F_eps(m1), F_eps(g), F_eps(s1sq), F_eps(s2sq)
R = TS({(0, 1): 1}); E1 = TS({(1, 0): e})
x1_over_r = TS.const(TS(), 1) + (S1SQ * ((1 - c**2) / 2)).shift(-2)
c1 = x1_over_r.inv() * c
u2 = R * c - l
w = R * R * (1 - c**2) + u2 * u2
X = TS.const(TS(), l**2)
for it in range(6):
    F = X * X - (w + S2SQ) * X + S2SQ * (u2 * u2)
    X = X - F * (X * 2 - (w + S2SQ)).inv()
log('x2^2 done')
x2 = X.pw(sp.Rational(1, 2), l)
c2 = u2 * x2.inv(); r2 = x2 + 1
r1_over_r = x1_over_r + m1F.shift(-1)
Dt = r1_over_r * r2 - ((E1 - gF - gF * c2) * (gF + Q - gF * c1)).shift(-1)
N1t = x1_over_r * x1_over_r - S1SQ.shift(-2) + (gF * gF * (1 - c2 * c2)).shift(-2)
N2 = X - S2SQ + gF * gF * (1 - c1 * c1)
Dti = Dt.inv()
H = N1t * N2 * Dti * Dti
Phi = (((E1 - gF) * (r2 - 1)).shift(-1) + (gF + Q) * (r1_over_r - m1F.shift(-1)) + (gF * (m1F * c1 + c2)).shift(-1)) * Dti
log('H, Phi done')
H0 = sp.factor(H.lead()); assert sp.simplify(H0 - P_rho / (l + 1)**2) == 0, H0
# psi1 * sqrtH0 = (H/H0)^(-1/2): radical-free
A1 = H.pw(sp.Rational(-1, 2), 1); A2 = Phi * A1
log('psi done')
def proj(P, o):
    v = P.d.get((o, 0), 0); gr = P.d.get((o, 1), 0)
    return (sp.cancel(sp.integrate(sp.expand(v), (c, -1, 1)) / 2),
            sp.cancel(sp.Rational(3, 2) * sp.integrate(sp.expand(c * gr), (c, -1, 1))))
pr = {(k, o): proj(P, o) for k, P in enumerate((A1, A2)) for o in range(3)}
log('projections done')

V = [ES({(o, 0): pr[(k, o)][0] for o in range(3)}) for k in (0, 1)]
G = [ES({(o, 0): pr[(k, o)][1] for o in range(3)}) for k in (0, 1)]
predR = G[0] * (V[0] * G[1] - V[1] * G[0]).inv()      # pred = rho' * predR
log('predR done')
# ---- local mass: rational parametrization removes both radicals (Q>1, l>0 <-> t>1, s>1)
if SYMQ:
    kap = (t**2 - 1) / (2 * t)
    PAR = {Q: (t**2 + 1) / (2 * t), l: kap * (sP**2 - 1) / (2 * sP)}
    rho_v = kap * (sP**2 + 1) / (2 * sP)
else:
    PAR = {}; rho_v = sp.sqrt(l**2 + Q**2 - 1)
lP = l.subs(PAR); QP = Q.subs(PAR) if SYMQ else Q
sub = lambda x: sp.cancel(sp.sympify(x).subs(PAR, simultaneous=True))
red_old = red
ES.simp = staticmethod(lambda v: sp.cancel(sp.expand(v)) if SYMQ else red_old(v))
ESP = lambda x: ES({k: sub(v) for k, v in x.d.items()})
m1P, gP, s1sqP, s2sqP = ESP(m1), ESP(g), ESP(s1sq), ESP(s2sq)
S2P = sp.factor(s1sqP.c(2))
sigv = sp.sqrt(S2P) if not SYMQ else sp.factor(kap * rho_v / (lP + 1 - QP**2))
if SYMQ: assert sp.cancel(sigv**2 - S2P) == 0
log('S2 =', S2P, ' sigma =', sigv)
u = ES({(k - 2, 0): v / S2P for (k, j), v in s1sqP.d.items() if k >= 2}) - 1
s1 = (u + 1).pw(sp.Rational(1, 2), 1) * sigv * EPS
Dm = (m1P + s1) * (1 + lP) - EPS * e * (gP + QP)
den = (gP * gP - s2sqP + lP**2).pw(sp.Rational(1, 2), rho_v)
rp = Dm * den.inv()
qq = ES({(k - 1, 0): v for (k, j), v in rp.d.items()})
mu_over_eps = (qq * qq + e**2) * qq.inv() * sp.Rational(1, 2)
murho = mu_over_eps * (rho_v / (lP + 1))
log('mu done; mu1 rho\' =', sp.factor(murho.c(0)))
predR = ESP(predR)
ES.IMAX = 2
T = (murho * predR).inv() * e - 1
log('T0 =', sp.factor(T.c(0)), ' T1 =', sp.factor(T.c(1)))
Dp = sp.factor(T.c(2))
log("Delta' =", Dp)
Rs = sp.Symbol('R')
target = (Q**2 - 1)**2 * (4 * Rs**2 - 9 * Rs + 5 * Q**2) / (20 * (Rs - Q**2)**3 * (Rs**2 - 2 * Rs + Q**2))
log("Delta' - closed form =", sp.cancel(Dp - sub(target.subs(Rs, l + 1))))
