"""Equation B (Maxwell on fixed RN), even parity: with h = 0, define a_e by Burton-Osburn's (B3) at h = 0,
a_e = (i w r^2 a_r + r^2 a_t')/(2(lam+1)), and find the source Z_B of
   f (f a_e')' + (w^2 - f L/r^2) a_e = Z_B
in terms of the current modes J^t, J^r, J^sharp (from their field equations at h = 0, checked in Sec. 2.1).
Ansatz: Z_B = c1 J^t' + c2 J^r + c3 J^t; c1, c2, c3 fitted at several r, then checked at other r."""
import sympy as sp
r, w = sp.symbols('r omega')
I = sp.I
def run(Mv, Qv, wv, lv):
    M, Q = sp.nsimplify(Mv), sp.nsimplify(Qv); L = lv*(lv + 1); lam = sp.Rational((lv + 2)*(lv - 1), 2)
    f = 1 - 2*M/r + Q**2/r**2
    d = lambda e, n=1: sp.diff(e, r, n)
    at, ar = sp.sin(r/3)/r**2 + sp.exp(-r/5), sp.log(r)/r
    Jt = d(at, 2) + 2/r*d(at) + I*wv*d(ar) - L/(r**2*f)*at + 2*I*wv/r*ar
    Jr = I*wv*d(at) - (wv**2 - f*L/r**2)*ar
    ae = (I*wv*r**2*ar + r**2*d(at))/(2*(lam + 1))
    lhs = f*d(f*d(ae)) + (wv**2 - f*L/r**2)*ae
    guess = r**2*f**2/(2*(lam + 1))*d(Jt) - I*wv*r**2/(2*(lam + 1))*Jr
    rem = lhs - guess
    ratio = [sp.N((rem/Jt).subs(r, rv), 15) for rv in (3, 5, 8)]
    cand = sp.simplify(-(2*f*(M*r - Q**2) - 0)/(2*(lam + 1)) )
    print(f'l={lv} Q={Qv} w={wv}: (lhs - guess)/J^t at r=3,5,8:', ratio)
    # test simple candidate c3 = r^2 f f'/(2(lam+1)) * (-1)? print f*fp*r^2/(2(lam+1)) for comparison
    for rv in (3, 5, 8):
        print('     candidates  -r^2 f f\'/(2(l+1)):', sp.N((-r**2*f*d(f)/(2*(lam + 1))).subs(r, rv), 12),
              '  r f^2/(lam+1):', sp.N((r*f**2/(lam + 1)).subs(r, rv), 12))
run(1, 0.3, sp.Rational(1, 3), 2)
run(1, 0.6, sp.Rational(2, 5), 3)

print('check of Z_B = r^2 f^2/(2(lam+1)) J^t\' - i w r^2/(2(lam+1)) J^r + f (r - M)/(lam+1) J^t:')
def check(Mv, Qv, wv, lv):
    M, Q = sp.nsimplify(Mv), sp.nsimplify(Qv); L = lv*(lv + 1); lam = sp.Rational((lv + 2)*(lv - 1), 2)
    f = 1 - 2*M/r + Q**2/r**2
    d = lambda e, n=1: sp.diff(e, r, n)
    at, ar = sp.cos(r/4)/r + sp.exp(-r/7)*r, sp.sin(r)/r**2
    Jt = d(at, 2) + 2/r*d(at) + I*wv*d(ar) - L/(r**2*f)*at + 2*I*wv/r*ar
    Jr = I*wv*d(at) - (wv**2 - f*L/r**2)*ar
    ae = (I*wv*r**2*ar + r**2*d(at))/(2*(lam + 1))
    lhs = f*d(f*d(ae)) + (wv**2 - f*L/r**2)*ae
    ZB = r**2*f**2/(2*(lam + 1))*d(Jt) - I*wv*r**2/(2*(lam + 1))*Jr + f*(r - M)/(lam + 1)*Jt
    print(f'  M={Mv} Q={Qv} w={wv} l={lv}:', [f'{abs(complex(sp.N((lhs - ZB).subs(r, rv), 30))):.1e}' for rv in (5, 7.5, 13)])
check(2, 1.1, sp.Rational(3, 7), 4)
check(1, 0.9, sp.Rational(5, 2), 1)
check(1, 0, sp.Rational(1, 5), 2)
