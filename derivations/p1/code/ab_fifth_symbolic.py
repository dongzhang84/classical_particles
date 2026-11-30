"""Stage 5. Usage: python ab_fifth_symbolic.py Q [l]  (rational Q; l symbolic if omitted).
Symbolic derivation of the large-R coefficient of the AB residual Delta' (psi split).
Truncated bivariate series in eps and r with exact sympy coefficients (functions of c, l)."""
import sympy as sp, time, sys
t0 = time.time()
def log(*a): print(f'[{time.time()-t0:7.1f}s]', *a, flush=True)

c, l = sp.symbols('c l', positive=True)
if len(sys.argv) > 2: l = sp.sympify(sys.argv[2])
Q = sp.sympify(sys.argv[1]) if len(sys.argv) > 1 else sp.Symbol('Q', positive=True)
e = sp.Integer(1)
IMAX = 2
def JMAX(i): return 5 - i   # +2 headroom: products are formed before dividing by r or r^2

def simp(x): return sp.cancel(sp.expand(x))

class TS:
    def __init__(self, d=None):
        self.d = {}
        for (i, j), v in (d or {}).items():
            if i <= IMAX and j <= JMAX(i):
                v = simp(v)
                if v != 0: self.d[(i, j)] = v
    @staticmethod
    def const(v): return TS({(0, 0): v})
    def __add__(s, o):
        o = o if isinstance(o, TS) else TS.const(o)
        d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return TS(d)
    __radd__ = __add__
    def __neg__(s): return TS({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-(o if isinstance(o, TS) else TS.const(o)))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, TS): return TS({k: v * o for k, v in s.d.items()})
        d = {}
        for (i, j), v in s.d.items():
            for (i2, j2), v2 in o.d.items():
                if i + i2 <= IMAX and j + j2 <= JMAX(i + i2):
                    d[(i + i2, j + j2)] = d.get((i + i2, j + j2), 0) + v * v2
        return TS(d)
    __rmul__ = __mul__
    def shift(s, m): return TS({(i, j + m): v for (i, j), v in s.d.items()})
    def lead(s): return s.d.get((0, 0), 0)
    def inv(s):
        a = s.lead(); assert a != 0
        delta = s * (1 / a) - 1
        out = TS.const(1); p = TS.const(1)
        for n in range(1, 8):
            p = p * (-delta); out = out + p
        return out * (1 / a)
    def powhalf(s, sign=1, sqrt_a=None):
        a = s.lead(); delta = s * (1 / a) - 1
        sa = sqrt_a if sqrt_a is not None else sp.sqrt(a)
        out = TS.const(1); p = TS.const(1); al = sp.Rational(sign, 2)
        for n in range(1, 8):
            p = p * delta; out = out + p * sp.binomial(al, n)
        return out * (sa if sign > 0 else 1 / sa)

EPS = lambda k, v: TS({(k, 0): v})
R = TS({(0, 1): 1})
# ---- balance condition m1(eps), as a series in eps only (exact up to eps^3)
eps = sp.Symbol('eps')
a1, a2, a3 = sp.symbols('a1 a2 a3')
m1s = a1 * eps + a2 * eps**2 + a3 * eps**3
gs = (eps * e - m1s * Q) / (l + m1s + 1)
f = sp.series((eps * e - gs) * (Q + gs) - m1s, eps, 0, 4).removeO()
sol = {}
for k, a in [(1, a1), (2, a2), (3, a3)]:
    sol[a] = sp.factor(sp.solve(sp.expand(f).coeff(eps, k).subs(sol), a)[0])
m1s = sp.expand(m1s.subs(sol))
gs = sp.expand(sp.series(gs.subs(sol), eps, 0, 4).removeO())
s1sq = sp.expand(sp.series(m1s**2 - (eps * e)**2 + 2 * eps * e * gs, eps, 0, 5).removeO())
log('balance: m1 =', sp.factor(m1s.coeff(eps, 1)), '+ ...')
# local mass mu(eps) to eps^3
S2 = sp.factor(s1sq.coeff(eps, 2))
s1 = eps * sp.sqrt(S2) * sp.series(sp.sqrt(sp.expand(s1sq / (eps**2 * S2))), eps, 0, 3).removeO()
s2sq_s = sp.expand(1 - Q**2 - 2 * Q * gs)
Dm = (m1s + s1) * (1 + l) - eps * e * (Q + gs)
rp = sp.series(Dm / sp.sqrt(l**2 - s2sq_s + gs**2), eps, 0, 4).removeO()
mu = sp.expand(sp.series((rp**2 + (eps * e)**2) / (2 * rp), eps, 0, 4).removeO())
log('mu done; mu1 =', sp.factor(mu.coeff(eps, 1)))
def ser_eps(x, kmax=IMAX):  # eps-polynomial -> TS
    x = sp.expand(x)
    return TS({(k, 0): x.coeff(eps, k) for k in range(kmax + 1)})
m1 = ser_eps(m1s); g = ser_eps(gs); S1SQ = ser_eps(s1sq); S2SQ = ser_eps(s2sq_s)
E1 = EPS(1, e)
# ---- source 1 (hole at origin): x1 = r + s1sq (1-c^2)/(2r);  c1 = z/x1
x1 = R + S1SQ * ((1 - c**2) / 2) * TS({(0, -1): 1}) if False else R + (S1SQ * ((1 - c**2) / 2)).shift(-1)
x1_over_r = TS.const(1) + (S1SQ * ((1 - c**2) / 2)).shift(-2)
c1 = TS.const(c) * x1_over_r.inv()
# ---- source 2 at z = l: x2^2 = X solves X^2 - (w+s)X + s u^2 = 0, X(r=0) = l^2
u = R * c - l
w = R * R * (1 - c**2) + u * u
X = TS.const(l**2)
for it in range(6):
    F = X * X - (w + S2SQ) * X + S2SQ * (u * u)
    dF = X * 2 - (w + S2SQ)
    X = X - F * dF.inv()
log('x2^2 done')
x2 = X.powhalf(sqrt_a=l)            # X = l^2 (1 + ...)
c2 = u * x2.inv()
r2 = x2 + 1
# D = r1 r2 - (e1 - g - g c2)(Q + g - g c1);  Dt = D / r
r1_over_r = x1_over_r + m1.shift(-1)
Dt = r1_over_r * r2 - ((E1 - g - g * c2) * (TS.const(Q) + g - g * c1)).shift(-1)
log('Dt lead', sp.factor(Dt.lead()))
N1t = x1_over_r * x1_over_r - S1SQ.shift(-2) + (g * g * (1 - c2 * c2)).shift(-2)   # (x1^2 - s1 + g^2(1-c2^2))/r^2
N2 = X - S2SQ + g * g * (1 - c1 * c1)
Dti = Dt.inv()
H = N1t * N2 * Dti * Dti
Phit = ((E1 - g) * (r2 - 1)).shift(-1) + (TS.const(Q) + g) * (r1_over_r - m1.shift(-1)) + (g * (m1 * c1 + c2)).shift(-1)
Phi = Phit * Dti
log('H, Phi done; H lead', sp.factor(H.lead()))
Hlead = sp.factor(H.lead())
sqrtH0 = sp.sqrt(l**2 + Q**2 - 1) / (l + 1)
assert sp.simplify(Hlead - sqrtH0**2) == 0, Hlead
psi1 = H.powhalf(sign=-1, sqrt_a=sqrtH0)
psi2 = Phi * psi1
log('psi done')
def proj(P, o):
    v = P.d.get((o, 0), 0); gr = P.d.get((o, 1), 0)
    val = sp.integrate(sp.expand(v), (c, -1, 1)) / 2
    grad = sp.Rational(3, 2) * sp.integrate(sp.expand(c * gr), (c, -1, 1))
    return sp.simplify(val), sp.simplify(grad)
pr = {(k, o): proj(P, o) for k, P in enumerate((psi1, psi2)) for o in range(3)}
log('projections done'); [log(k, [sp.N(x, 15) for x in vv]) for k, vv in pr.items()]; log('mu', [sp.N(mu.coeff(eps, k), 15) for k in range(4)])
v = [sum(pr[(k, o)][0] * eps**o for o in range(3)) for k in (0, 1)]
gg = [sum(pr[(k, o)][1] * eps**o for o in range(3)) for k in (0, 1)]
pred = gg[0] / (v[0] * gg[1] - v[1] * gg[0])
T = sp.series((eps * e / mu) / pred - 1, eps, 0, 3).removeO()
log('T series done')
T1 = sp.simplify(T.coeff(eps, 1)); Dp = sp.simplify(T.coeff(eps, 2))
log('T/eps (should vanish):', T1)
log("Delta' =", Dp)
lam = sp.Symbol('lam', positive=True)
ser = sp.series(Dp.subs(l, 1 / lam - 1), lam, 0, 5)
log('series in lam = 1/R:', sp.simplify(ser))
