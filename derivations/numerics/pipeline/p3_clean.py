"""Step 1b-1 (part 2, clean version): test BO's even-parity master-function relations one by one.
Take arbitrary test functions for the six RW-gauge fields, compute all ten source modes with the
field operators (checked in p1_fieldeqs.py; such sources automatically obey the conservation laws),
build the master functions from the fields with BO's inverse relations (B2), (B3), and test:
  (3.14) h_rr reconstruction, (3.17) K from h_even, (3.18) a_t, (3.19) a_r,
  (3.20) master equations with coefficients (3.21)-(3.24) and sources (3.25)-(3.26),
  and the alternative form (B4) with (B8)-(B10).
"""
import sympy as sp
r = sp.symbols('r', positive=True)
I = sp.I
d = lambda e, n=1: sp.diff(e, r, n)

def check(Mv, Qv, wv, lv):
    M, Q, w = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(wv)
    L = lv*(lv + 1); lam = sp.Rational((lv + 2)*(lv - 1), 2)
    f = 1 - 2*M/r + Q**2/r**2
    Htt = sp.exp(-r/7)*(1 + 1/r); Htr = sp.sin(r/3)/r; Hrr = 1/(r**2 + 1); K = sp.cos(r/5)/r**2
    at = sp.log(r)/r**3; ar = sp.exp(-r/3)
    src = {
     'Jt': d(at, 2) + 2/r*d(at) + I*w*d(ar) - L/(r**2*f)*at + 2*I*w/r*ar
           + Q/(2*r**2*f)*d(Htt) - f*Q/(2*r**2)*d(Hrr) + Q/r**2*d(K) + Q*(Q**2 - M*r)/(r**5*f**2)*(Htt + f**2*Hrr),
     'Jr': I*w*d(at) + I*w*Q/(2*r**2*f)*Htt - I*w*f*Q/(2*r**2)*Hrr + I*w*Q/r**2*K - (w**2 - f*L/r**2)*ar,
     'Qtt': -d(K, 2) - (2*Q**2 + r*(3*r - 5*M))/(f*r**3)*d(K) + f/r*d(Hrr) + (L - 2)/(2*f*r**2)*K
            - (4*Q**2 - r*(4*M + r*(L + 2)))/(2*r**4)*Hrr - Q**2/(r**4*f**2)*Htt - 2*Q/(r**2*f)*d(at) - 2*I*w*Q/(r**2*f)*ar,
     'Qtr': -I*w*d(K) - L/(2*r**2)*Htr + I*w*f/r*Hrr - I*w*(2*Q**2 + r*(r - 3*M))/(r**3*f)*K,
     'Qrr': f*(r - M)/r**2*d(K) - f/r*d(Htt) + (w**2 - f*(L - 2)/(2*r**2))*K - f**2/r**2*Hrr
            - (2*Q**2 - r*(4*M + r*L))/(2*r**4)*Htt - 2*I*w*f/r*Htr + 2*f*Q/r**2*d(at) + 2*I*w*f*Q/r**2*ar,
     'Qr': d(Htt) - f*d(K) - (r - M)/(r**2*f)*Htt + I*w*Htr + f*(r - M)/r**2*Hrr + 4*Q/r**2*at,
     'Qsharp': Htt/f - f*Hrr,
    }
    Jt, Jr, Qtt, Qtr, Qrr, Qr, Qsh = [src[k] for k in ['Jt', 'Jr', 'Qtt', 'Qtr', 'Qrr', 'Qr', 'Qsharp']]
    P = r*(3*M + lam*r) - 2*Q**2
    he = r/(lam + 1)*K + f*r**3/((lam + 1)*P)*(f*Hrr - r*d(K))                                          # (B2)
    ae = (I*w*r**2*ar + r**2*d(at) + Q/(2*f)*Htt - Q*f*r*(r*(lam + 2) - M)/(2*r*(3*M + lam*r) - 4*Q**2)*Hrr
          + Q*f*r**3/P*d(K))/(2*(lam + 1))                                                                # (B3)
    tests = {}
    # NOTE: BO's printed (3.14) has the signs of its three a_t', a_t, a_r terms reversed; corrected here.
    tests['(3.14) h_rr'] = Hrr - (r**2/(2*f)*d(K, 2) + (r - M)/f**2*d(K) + (r**2*w**2/(2*f**3) - (lv + 2)*(lv - 1)/(2*f**2))*K
           + 2*Q/f**2*d(at) + 4*Q/(r*f**2)*at + 2*I*w*Q/f**2*ar + r/(2*f)*d(Qsh) + r**2/(2*f)*Qtt
           - (4*Q**2 - r*(12*M + r*(L - 4)))/(4*r**2*f**2)*Qsh - r**2/(2*f**3)*Qrr - r/f**2*Qr)
    tests['(3.17) K'] = K - (2*f*(lam + 1)*r**3*P*d(he)
         - (lam + 1)*(-2*r**2*(6*M**2 + 3*lam*M*r + lam*(lam + 1)*r**2) + 2*Q**2*r*(11*M + 2*(lam - 1)*r) - 8*Q**4)*he
         - 4*r**5*f*Q*d(at) - 4*I*w*r**5*f*Q*ar - 2*r**7*f**2*Qtt - 2*r**3*f*Q**2*Qsh) \
        / (2*r*(-2*Q**2*r*(2*M + lam*r) + (lam + 1)*r**3*(3*M + lam*r) + 2*Q**4))
    tests['(3.18) a_t'] = at - (f*d(ae + Q/(2*r)*he) - r**2*f/(2*(lam + 1))*Jt)
    tests['(3.19) a_r'] = ar - (-I*w/f*(ae + Q/(2*r)*he) + r**2/(2*f*(lam + 1))*Jr)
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
    dd = lambda X: f*d(f*d(X))
    tests['(3.20) h row'] = dd(he) + (w**2 + al)*he + be*ae - S
    tests['(3.20) a row'] = dd(ae) + ga*he + (w**2 + si)*ae - Z
    U = f*(-Q**2*r**2*(39*M**2 + 32*lam*M*r + 4*(lam - 1)*lam*r**2)
           + r**3*(9*M**3 + 9*M**2*r*(2*lam + 1) + 3*lam*(3*lam + 2)*M*r**2 + 2*lam**2*(lam + 1)*r**3)
           + 4*Q**4*r*(8*M + 3*lam*r) - 8*Q**6)/(r**4*P**2)
    W = -f*(-3*M**2*r + M*(Q**2 + 3*r**2) + lam*(lam + 2)*r**3)/(r**2*P**2)
    tests['alpha vs -U-3MW'] = al - (-U - 3*M*W)
    tests['sigma vs -U+3MW'] = si - (-U + 3*M*W)
    print(f'l={lv} M={Mv} Q={Qv} omega={wv}', flush=True)
    for name, e in tests.items():
        vals = [complex(sp.N(e.subs(r, rv), 25)) for rv in (sp.Rational(37, 10), sp.Rational(61, 10))]
        print(f'   {name:18s} residual at r=3.7, 6.1: {abs(vals[0]):.3e}  {abs(vals[1]):.3e}', flush=True)

check(1, 0.6, sp.Rational(2, 7), 2)
check(1, 0.3, 0, 3)
