"""Step 1b-1 (part 2): check Burton & Osburn's even-parity master-function formalism
(reconstruction of the fields from the master functions, the master equations' coefficients, and
their source terms), as transcribed below.

Method.  Treat the master equations  (d^2/dr*^2 + w^2 + [[al, be], [ga, si]]) (h, a) = (S, Z)
as rules giving h'' and a'' in terms of (h, h', a, a') and the sources.  Build every field from the
reconstruction formulas, apply the field equations (the operators checked in p1_fieldeqs.py),
reduce all higher derivatives of h, a with the rules, and require the result to equal the source
modes identically: residuals are evaluated at random values of (h, h', a, a') and of r.
Sources: explicit test functions for J^r, Q^tr, Q^rr, Q^t, Q^r, Q^sharp; the remaining J^t, J^sharp,
Q^tt, Q^flat follow from the four even-parity conservation laws, solved algebraically.
"""
import sympy as sp, random
r = sp.symbols('r', positive=True)
h0, h1, a0, a1 = sp.symbols('h0 h1 a0 a1')
I = sp.I

def run(Mv, Qv, wv, lv, label, zero_src=False):
    M, Q, w = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(wv)
    L = lv*(lv + 1); lam = sp.Rational((lv + 2)*(lv - 1), 2)
    f = 1 - 2*M/r + Q**2/r**2
    # ---- sources (test functions + conservation laws) ----
    Jr = sp.cos(r/3)/r; Qtr = sp.sin(r/2)*r; Qrr = sp.exp(-r/4); Qt = 1/(r + 2); Qr = sp.log(r)/r; Qsh = r**2/(r**2 + 1)
    if zero_src:
        Jr = Qtr = Qrr = Qt = Qr = Qsh = sp.Integer(0)
    d = lambda e, n=1: sp.diff(e, r, n)
    Qtt = sp.Integer(0) if zero_src else (d(Qtr) - 2*Q*Jr/(r**2*f) - 2*(M - r)/(r**2*f)*Qtr - L/(2*r**2)*Qt)/(I*w)          # (2.38)
    Qfl = I*w*Qt - 2/r*Qr + (lv + 2)*(lv - 1)/(2*r**2)*Qsh - d(Qr)                           # (2.40)
    Jt = sp.Integer(0) if zero_src else -(f*(Q**2 - M*r)/r**3*Qtt + I*w*Qtr + ((r - M)/(r**2*f) - 3/r)*Qrr + L/(2*r**2)*Qr
           + f/r*Qfl - d(Qrr))*r**2/(2*Q*f)                                                     # (2.39)
    Jsh = sp.Integer(0) if zero_src else -(I*w*Jt - 2/r*Jr - d(Jr))*r**2/L                                                     # (2.36)
    if zero_src:
        Qtt = Qfl = Jt = Jsh = sp.Integer(0)
    src = dict(Jt=Jt, Jr=Jr, Jsharp=Jsh, Qtt=Qtt, Qtr=Qtr, Qrr=Qrr, Qt=Qt, Qr=Qr, Qflat=Qfl, Qsharp=Qsh)
    # ---- master equations ----
    P = r*(3*M + lam*r) - 2*Q**2
    al = 2*f*(Q**2*r**2*(21*M**2 + 16*lam*M*r + 2*(lam - 1)*lam*r**2)
              - r**3*(9*M**3 + 9*lam*M**2*r + 3*lam**2*M*r**2 + lam**2*(lam + 1)*r**3)
              - 2*Q**4*r*(8*M + 3*lam*r) + 4*Q**6)/(r**4*P**2)
    be = 8*f*Q*(-3*M**2*r + M*(Q**2 + 3*r**2) + lam*(lam + 2)*r**3)/(r**2*P**2)
    si = -2*f*(-2*Q**2*r**2*(9*M**2 + 8*lam*M*r + (lam - 1)*lam*r**2) + 2*Q**4*r*(8*M + 3*lam*r)
               + (lam + 1)*r**4*(3*M + lam*r)**2 - 4*Q**6)/(r**4*P**2)
    ga = lam*f*Q*(-3*M**2*r + M*(Q**2 + 3*r**2) + lam*(lam + 2)*r**3)/(r**2*P**2)
    S = (r**2*f*Qr + r**3*Qrr - f*P/r*Qsh - I*w*r**4*f/(lam + 1)*Qtr + r**4*f**3/(lam + 1)*d(Qtt)
         - f**2*r*(r**2*(12*M**2 + 3*(lam - 3)*M*r + (lam - 1)*lam*r**2) + 2*Q**2*r*(5*r - 8*M) + 4*Q**4)
           /((lam + 1)*P)*Qtt + 2*Q*r**2*f**2/(lam + 1)*Jt)/P
    Z = (r**2*Q/(2*P)*(I*w*r*f/(lam + 1)*Qtr
                       + f**2*(r*(2*(lam + 3)*Q**2 + lam*(lam + 1)*r**2) - M*(2*Q**2 + (lam + 3)*r**2))
                         /(r*(lam + 1)*P)*Qtt - Qrr - f/r*Qr - f**3*r/(lam + 1)*d(Qtt))
         + r**2*f**2/(2*(lam + 1))*d(Jt) - I*w*r**2/(2*(lam + 1))*Jr
         - f*(Q**4 + Q**2*r*(3*r - 4*M) + r**2*(M - r)*(3*M + lam*r))/(r*(lam + 1)*P)*Jt)
    # d^2/dr*^2 X = f (f X')' = f^2 X'' + f f' X'
    fp = d(f)
    h2 = (S - (w**2 + al)*h0 - be*a0 - f*fp*h1)/f**2
    a2 = (Z - ga*h0 - (w**2 + si)*a0 - f*fp*a1)/f**2
    def D(e):
        return sp.diff(e, r) + h1*sp.diff(e, h0) + h2*sp.diff(e, h1) + a1*sp.diff(e, a0) + a2*sp.diff(e, a1)
    # ---- reconstruction ----
    at = f*D(a0 + Q/(2*r)*h0) - r**2*f/(2*(lam + 1))*Jt                                          # (3.18)
    ar = -I*w/f*(a0 + Q/(2*r)*h0) + r**2/(2*f*(lam + 1))*Jr                                     # (3.19)
    K = (2*f*(lam + 1)*r**3*P*h1
         - (lam + 1)*(-2*r**2*(6*M**2 + 3*lam*M*r + lam*(lam + 1)*r**2) + 2*Q**2*r*(11*M + 2*(lam - 1)*r) - 8*Q**4)*h0
         - 4*r**5*f*Q*D(at) - 4*I*w*r**5*f*Q*ar - 2*r**7*f**2*Qtt - 2*r**3*f*Q**2*Qsh) \
        / (2*r*(-2*Q**2*r*(2*M + lam*r) + (lam + 1)*r**3*(3*M + lam*r) + 2*Q**4))             # (3.17)
    # NOTE: BO's printed (3.14) has the signs of its three a_t', a_t, a_r terms reversed; corrected here.
    Hrr = (r**2/(2*f)*D(D(K)) + (r - M)/f**2*D(K) + (r**2*w**2/(2*f**3) - (lv + 2)*(lv - 1)/(2*f**2))*K
           + 2*Q/f**2*D(at) + 4*Q/(r*f**2)*at + 2*I*w*Q/f**2*ar + r/(2*f)*d(Qsh) + r**2/(2*f)*Qtt
           - (4*Q**2 - r*(12*M + r*(L - 4)))/(4*r**2*f**2)*Qsh - r**2/(2*f**3)*Qrr - r/f**2*Qr)   # (3.14)
    Htr = 2/L*(I*w*r*f*Hrr - I*w*r**2*D(K) - I*w*(2*Q**2 + r*(r - 3*M))/(r*f)*K - r**2*Qtr)      # (3.15)
    Htt = f**2*Hrr + f*Qsh                                                                      # (3.16)
    # ---- field operators (verified against our own derivation in p1_fieldeqs.py) ----
    ops = {
     'Jt': D(D(at)) + 2/r*D(at) + I*w*D(ar) - L/(r**2*f)*at + 2*I*w/r*ar
           + Q/(2*r**2*f)*D(Htt) - f*Q/(2*r**2)*D(Hrr) + Q/r**2*D(K) + Q*(Q**2 - M*r)/(r**5*f**2)*(Htt + f**2*Hrr),
     'Jr': I*w*D(at) + I*w*Q/(2*r**2*f)*Htt - I*w*f*Q/(2*r**2)*Hrr + I*w*Q/r**2*K - (w**2 - f*L/r**2)*ar,
     'Jsharp': f*D(ar) + I*w/f*at - 2*(Q**2 - M*r)/r**3*ar,
     'Qtt': -D(D(K)) - (2*Q**2 + r*(3*r - 5*M))/(f*r**3)*D(K) + f/r*D(Hrr) + (L - 2)/(2*f*r**2)*K
            - (4*Q**2 - r*(4*M + r*(L + 2)))/(2*r**4)*Hrr - Q**2/(r**4*f**2)*Htt - 2*Q/(r**2*f)*D(at) - 2*I*w*Q/(r**2*f)*ar,
     'Qtr': -I*w*D(K) - L/(2*r**2)*Htr + I*w*f/r*Hrr - I*w*(2*Q**2 + r*(r - 3*M))/(r**3*f)*K,
     'Qrr': f*(r - M)/r**2*D(K) - f/r*D(Htt) + (w**2 - f*(L - 2)/(2*r**2))*K - f**2/r**2*Hrr
            - (2*Q**2 - r*(4*M + r*L))/(2*r**4)*Htt - 2*I*w*f/r*Htr + 2*f*Q/r**2*D(at) + 2*I*w*f*Q/r**2*ar,
     'Qt': -D(Htr) - I*w*Hrr + 2*(Q**2 - M*r)/(r**3*f)*Htr - I*w/f*K - 4*Q/r**2*ar,
     'Qr': D(Htt) - f*D(K) - (r - M)/(r**2*f)*Htt + I*w*Htr + f*(r - M)/r**2*Hrr + 4*Q/r**2*at,
     'Qflat': f*D(D(K)) - D(D(Htt)) + 2*(r - M)/r**2*D(K) - (2/r - (r - M)/(r**2*f))*D(Htt)
              - f*(r - M)/r**2*D(Hrr) - 2*I*w*D(Htr) + L/(2*r**2*f)*(Htt - f**2*Hrr)
              + 2*(r - M)*(Q**2 - M*r)/(f**2*r**5)*(Htt + f**2*Hrr) + w**2*Hrr + w**2/f*K
              - 2*I*w*(r - M)/(r**2*f)*Htr - 4*Q/r**2*D(at) - 4*I*w*Q/r**2*ar,
     'Qsharp': Htt/f - f*Hrr,
    }
    random.seed(7)
    print(label, flush=True)
    worst = 0
    for trial in range(2):
        pt = {r: sp.Rational(random.randint(30, 90), 10), h0: sp.Rational(random.randint(-9, 9), 7),
              h1: sp.Rational(random.randint(-9, 9), 5), a0: sp.Rational(random.randint(-9, 9), 3),
              a1: sp.Rational(random.randint(-9, 9), 11)}
        for name, op in ops.items():
            res = complex(sp.N((op - src[name]).subs(pt), 30))
            scale = abs(complex(sp.N(src[name].subs(pt), 30))) + 1
            worst = max(worst, abs(res)/scale)
            if trial == 0:
                print(f'   {name:7s} residual {abs(res):.2e}  (source {abs(complex(sp.N(src[name].subs(pt), 20))):.3e})', flush=True)
    print('   worst relative residual over two random points:', f'{worst:.2e}', flush=True)

import sys
if len(sys.argv) > 1 and sys.argv[1] == 'hom':
    run(1, 0.6, sp.Rational(2, 7), 2, 'homogeneous: l = 2, M = 1, Q = 3/5, omega = 2/7', zero_src=True)
    run(1, 0.6, 0, 3, 'homogeneous: l = 3, M = 1, Q = 3/5, omega = 0', zero_src=True)
else:
    run(1, 0.6, sp.Rational(2, 7), 2, 'l = 2, M = 1, Q = 3/5, omega = 2/7')
    run(1, 0.3, sp.Rational(3, 2), 4, 'l = 4, M = 1, Q = 3/10, omega = 3/2')
