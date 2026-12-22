"""Static point charge in equilibrium outside an RN hole: solve the even-parity master equations
(Sec. 2 of the working document) mode by mode for l >= 2 and compare the reconstructed RW-gauge
fields with the l-components of the BGR closed-form field (Sec. 3.2), which is in RW gauge for l >= 2.

omega = 0.  Master equations  f (f psi')' + V psi = S,  psi = (h_even, a_even),  V = [[al, be], [ga, si]].
Source: Q^tt = cQ delta(r-b), J^t = cJ delta(r-b) (eq. 2.3), so S, Z = A delta + B delta'.
Jumps at r = b:  [psi] = B/f_b^2,   [psi'] = (A + f_b f'_b [psi]) / f_b^2.
Homogeneous solutions: regular at the horizon (Frobenius series, then integration outward),
decaying at infinity (leading behaviour r^-l, integration inward from large r).
Fields off the particle (sources zero there): K (3.17), a_t (3.18), h_rr (2.2), h_tt = f^2 h_rr.
Comparison: K_l = W_l / N_l, h_tt,l = f W_l / N_l, a_t,l = -P_l / N_l, where W_l, P_l are Legendre
coefficients of BGR's W and delta Phi = P, N_l = sqrt((2l+1)/(4 pi)).
"""
import sympy as sp, mpmath as mp, sys
mp.mp.dps = 30
r = sp.symbols('r', positive=True)
h0, h1, a0, a1 = sp.symbols('h0 h1 a0 a1')

def setup(M, Q, lv):
    lam = sp.Rational((lv + 2)*(lv - 1), 2); L = lv*(lv + 1)
    f = 1 - 2*M/r + Q**2/r**2
    P = r*(3*M + lam*r) - 2*Q**2
    al = 2*f*(Q**2*r**2*(21*M**2 + 16*lam*M*r + 2*(lam - 1)*lam*r**2)
              - r**3*(9*M**3 + 9*lam*M**2*r + 3*lam**2*M*r**2 + lam**2*(lam + 1)*r**3)
              - 2*Q**4*r*(8*M + 3*lam*r) + 4*Q**6)/(r**4*P**2)
    be = 8*f*Q*(-3*M**2*r + M*(Q**2 + 3*r**2) + lam*(lam + 2)*r**3)/(r**2*P**2)
    si = -2*f*(-2*Q**2*r**2*(9*M**2 + 8*lam*M*r + (lam - 1)*lam*r**2) + 2*Q**4*r*(8*M + 3*lam*r)
               + (lam + 1)*r**4*(3*M + lam*r)**2 - 4*Q**6)/(r**4*P**2)
    ga = lam*f*Q*(-3*M**2*r + M*(Q**2 + 3*r**2) + lam*(lam + 2)*r**3)/(r**2*P**2)
    fp = sp.diff(f, r)
    h2 = (-al*h0 - be*a0 - f*fp*h1)/f**2
    a2 = (-ga*h0 - si*a0 - f*fp*a1)/f**2
    D = lambda e: sp.diff(e, r) + h1*sp.diff(e, h0) + h2*sp.diff(e, h1) + a1*sp.diff(e, a0) + a2*sp.diff(e, a1)
    at = f*D(a0 + Q/(2*r)*h0)
    K = (2*f*(lam + 1)*r**3*P*h1
         - (lam + 1)*(-2*r**2*(6*M**2 + 3*lam*M*r + lam*(lam + 1)*r**2) + 2*Q**2*r*(11*M + 2*(lam - 1)*r) - 8*Q**4)*h0
         - 4*r**5*f*Q*D(at)) / (2*r*(-2*Q**2*r*(2*M + lam*r) + (lam + 1)*r**3*(3*M + lam*r) + 2*Q**4))
    Hrr = (r**2/(2*f)*D(D(K)) + (r - M)/f**2*D(K) - (lv + 2)*(lv - 1)/(2*f**2)*K
           + 2*Q/f**2*D(at) + 4*Q/(r*f**2)*at)                                     # eq. (2.2), omega = 0, no source
    Htt = f**2*Hrr
    args = (r, h0, h1, a0, a1)
    fields_sym = {'K': K, 'at': at, 'Htt': Htt}
    fields = {k: sp.lambdify(args, v, 'mpmath') for k, v in fields_sym.items()}
    dfields_sym = {'dHtt': D(Htt), 'dat': D(at), 'dK': D(K)}      # radial derivatives, higher derivatives of psi eliminated
    rhs = sp.lambdify(args, [h1, h2, a1, a2], 'mpmath')
    U = sp.Matrix([[al, be], [ga, si]]).applyfunc(lambda e: sp.cancel(e/f))   # factor f cancelled: regular at r+
    return dict(f=f, fp=fp, P=P, lam=lam, U=U, rhs=rhs, fields=fields, al=al, be=be, ga=ga, si=si,
                dfields_sym=dfields_sym, fields_sym=fields_sym, args=args)

def horizon_coeffs(M, Q, S, nser):
    """Taylor coefficients of f and U = V/f about r+, computed numerically with mpmath.taylor
    (symbolic series is very slow when r+ is irrational)."""
    with mp.workdps(60):
        rp = mp.mpf(sp.N(M, 70)) + mp.sqrt(mp.mpf(sp.N(M, 70))**2 - mp.mpf(sp.N(Q, 70))**2)
        ff = sp.lambdify(r, S['f'], 'mpmath')
        Uf = [[sp.lambdify(r, S['U'][i, j], 'mpmath') for j in range(2)] for i in range(2)]
        fk = mp.taylor(ff, rp, nser + 1)
        Ut = [[mp.taylor(Uf[i][j], rp, nser) for j in range(2)] for i in range(2)]
        Uk = [mp.matrix([[Ut[i][j][k] for j in range(2)] for i in range(2)]) for k in range(nser + 1)]
    return rp, fk, Uk

def horizon_solutions(M, Q, S, nser=8, x0=None):
    rp, fk, Uk = horizon_coeffs(M, Q, S, nser)
    sols = []
    for c0 in (mp.matrix([1, 0]), mp.matrix([0, 1])):
        c = [c0]
        for n in range(1, nser + 1):
            acc = mp.matrix(2, 1)
            for k in range(2, n + 1):
                acc += n*fk[k]*(n - k + 1)*c[n - k + 1]
            for k in range(0, n):
                acc += Uk[k]*c[n - 1 - k]
            c.append(-acc/(n**2*fk[1]))
        sols.append(c)
    return rp, sols

def integrate(rhs, r0, y0, r1):
    sol = mp.odefun(lambda t, y: rhs(t, *y), r0, y0)
    return sol(r1)

def solve_mode(Mv, Qv, bv, lv, m=1, test_r=(), Rfac=200, return_fns=False):
    M, Q, b = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(bv)
    S = setup(M, Q, lv)
    f = S['f']; fb = f.subs(r, b)
    Nl = sp.sqrt(sp.Rational(2*lv + 1)/(4*sp.pi))
    q = (M*b - Q**2)/(Q*b*sp.sqrt(fb))*m
    cQ = 8*sp.pi*m*Nl/(b**2*sp.sqrt(fb)); cJ = 4*sp.pi*q*Nl/b**2
    lam, P = S['lam'], S['P']
    # source coefficient functions: S = g1 Qtt + g2 Qtt' + g3 Jt ; Z = k1 Qtt + k2 Qtt' + k3 Jt + k4 Jt'
    g1 = -f**2*r*(r**2*(12*M**2 + 3*(lam - 3)*M*r + (lam - 1)*lam*r**2) + 2*Q**2*r*(5*r - 8*M) + 4*Q**4)/((lam + 1)*P)/P
    g2 = r**4*f**3/(lam + 1)/P
    g3 = 2*Q*r**2*f**2/(lam + 1)/P
    k1 = r**2*Q/(2*P)*f**2*(r*(2*(lam + 3)*Q**2 + lam*(lam + 1)*r**2) - M*(2*Q**2 + (lam + 3)*r**2))/(r*(lam + 1)*P)
    k2 = -r**2*Q/(2*P)*f**3*r/(lam + 1)
    k3 = -f*(Q**4 + Q**2*r*(3*r - 4*M) + r**2*(M - r)*(3*M + lam*r))/(r*(lam + 1)*P)
    k4 = r**2*f**2/(2*(lam + 1))
    # g(r) delta'(r-b) = g(b) delta' - g'(b) delta
    A = sp.Matrix([(g1*cQ + g3*cJ).subs(r, b) - (sp.diff(g2, r)*cQ).subs(r, b),
                   (k1*cQ + k3*cJ).subs(r, b) - (sp.diff(k2, r)*cQ + sp.diff(k4, r)*cJ).subs(r, b)])
    B = sp.Matrix([(g2*cQ).subs(r, b), (k2*cQ + k4*cJ).subs(r, b)])
    fpb = S['fp'].subs(r, b)
    jump0 = B/fb**2
    jump1 = (A + fb*fpb*jump0)/fb**2
    J = [mp.mpf(sp.N(v, 40)) for v in list(jump0) + list(jump1)]
    jump = [J[0], J[2], J[1], J[3]]                 # order (h, h', a, a')
    # inside: regular at horizon
    rpv, ser = horizon_solutions(M, Q, S)
    bm = mp.mpf(sp.N(b, 40))
    x0 = (bm - rpv)*mp.mpf('0.002')
    ins = []
    for c in ser:
        val = [sum(c[k][i]*x0**k for k in range(len(c))) for i in (0, 1)]
        der = [sum(k*c[k][i]*x0**(k - 1) for k in range(1, len(c))) for i in (0, 1)]
        y0 = [val[0], der[0], val[1], der[1]]
        ins.append(mp.odefun(lambda t, y: S['rhs'](t, *y), rpv + x0, y0))
    # outside: decaying, start at large r with leading r^-l behaviour (both components)
    R = bm*Rfac
    outs = []
    for comp in (0, 1):
        y0 = [0, 0, 0, 0]
        y0[2*comp] = R**(-lv); y0[2*comp + 1] = -lv*R**(-lv - 1)
        # inward integration in t = -ln r (odefun integrates forward only; in ln r the Taylor
        # steps stay O(1) instead of O(r), so the long range R -> b costs few steps)
        g = mp.odefun(lambda t, y: [-mp.exp(-t)*v for v in S['rhs'](mp.exp(-t), *y)], -mp.log(R), y0)
        outs.append(lambda rv, g=g: g(-mp.log(rv)))
    Yin = mp.matrix([[ins[j](bm)[i] for j in range(2)] for i in range(4)])
    Yout = mp.matrix([[outs[j](bm)[i] for j in range(2)] for i in range(4)])
    # Yout c_out - Yin c_in = jump
    Mmat = mp.matrix(4, 4)
    for i in range(4):
        for j in range(2):
            Mmat[i, j] = Yout[i, j]; Mmat[i, 2 + j] = -Yin[i, j]
    cvec = mp.lu_solve(Mmat, mp.matrix(jump))
    def psi(rv):
        if rv > bm:
            return [sum(cvec[j]*outs[j](rv)[i] for j in range(2)) for i in range(4)]
        return [sum(cvec[2 + j]*ins[j](rv)[i] for j in range(2)) for i in range(4)]
    def fields(rv):
        y = psi(rv)
        return {k: fn(rv, *y) for k, fn in S['fields'].items()}
    # BGR Legendre components
    Mm, Qm, bmv = mp.mpf(sp.N(M, 40)), mp.mpf(sp.N(Q, 40)), bm
    G2 = Mm**2 - Qm**2; fbm = 1 - 2*Mm/bmv + Qm**2/bmv**2
    def W(rv, x):
        N_ = (rv - Mm)*(bmv - Mm) - G2*x
        D_ = mp.sqrt((rv - Mm)**2 + (bmv - Mm)**2 - 2*(rv - Mm)*(bmv - Mm)*x - G2*(1 - x**2))
        return 2*m/(bmv*rv*mp.sqrt(fbm))*N_/D_
    Nlm = mp.sqrt(mp.mpf(2*lv + 1)/(4*mp.pi))
    def reference(rv):
        rv = mp.mpf(rv)
        Wl = (2*lv + 1)/mp.mpf(2)*mp.quad(lambda x: W(rv, x)*mp.legendre(lv, x), [-1, 0, 0.9, 0.99, 0.999, 1])
        Pl = (Mm*rv - Qm**2)/(2*rv*Qm)*Wl
        fr = 1 - 2*Mm/rv + Qm**2/rv**2
        return {'K': Wl/Nlm, 'Htt': fr*Wl/Nlm, 'at': -Pl/Nlm}
    if return_fns:
        return fields, reference
    out = []
    for rv in test_r:
        rv = mp.mpf(rv)
        out.append((rv, fields(rv), reference(rv)))
    return out

if __name__ == '__main__':
    cases = [(1, '0.6', 7, [2, 3, 4], ['3', '5.5', '9', '15']), (1, '0.9', 4, [2, 5], ['1.8', '3.2', '5', '12'])]
    for (Mv, Qv, bv, ls, rs) in cases:
        for lv in ls:
            res = solve_mode(Mv, Qv, bv, lv, test_r=rs)
            print(f'l = {lv}  (M={Mv}, Q={Qv}, b={bv})', flush=True)
            for rv, got, ref in res:
                print('   r =', mp.nstr(rv, 4), '  '.join(f"{k}: {mp.nstr(got[k], 12)} / BGR {mp.nstr(ref[k], 12)} "
                                                        f"(rel {mp.nstr(abs(got[k]/ref[k] - 1), 2)})" for k in ['K', 'Htt', 'at']), flush=True)
