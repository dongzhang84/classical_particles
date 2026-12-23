"""Route B (Lorenz gauge): transform each mode of the closed-form field to Lorenz gauge with a static
gauge vector xi_a = (0, xr Y, X d_th Y, 0) solving (p8_gauge_eqs.py)
  r^4 f xr'' + 2r(r^2 - Q^2) xr' - (L r^2 + 2 r^2 - 4 M r + 2 Q^2) xr + 2 r L X = -2 r (M r - Q^2) W / f
  r^4 f X''  + 2r(M r - Q^2) X'   - (L r^2 - 2 Q^2) X + 2 r (r^2 - 2 M r + Q^2) xr = 0
(L = l(l+1); for l = 0 only the first equation, without X).  Inner side: two solutions analytic at r+
(Frobenius, numerical Taylor) plus a particular solution started with zero data near r+; outer side:
two solutions decaying like r^-l, r^-l-2 plus a particular solution started with zero data at large R;
C^1 matching at r = b (the source is continuous).  Then
  dN^L = dN + sqrt(f) f' xr / 2,   dPhi^L = dPhi - f xr Q / r^2,
mode sum with fitted B (Lorenz gauge, standard tail), RN charge mode for the hole's charge, C_own."""
import numpy as np, warnings, sys, time
warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
from static_fast import StaticMode
from p7_route_a import regularize
import sympy as sp

def gauge_rhs(M, Q, L, Wfun):
    def rhs(r, y):
        xr, dxr, X, dX = y
        f = 1 - 2*M/r + Q*Q/r**2
        W = Wfun(r)
        A = r**4*f
        ddxr = (-2*r*(M*r - Q*Q)*W/f - 2*r*(r*r - Q*Q)*dxr + (L*r*r + 2*r*r - 4*M*r + 2*Q*Q)*xr - 2*r*L*X)/A
        if L == 0:
            return [dxr, ddxr, 0.0, 0.0]
        ddX = (-2*r*(M*r - Q*Q)*dX + (L*r*r - 2*Q*Q)*X - 2*r*(r*r - 2*M*r + Q*Q)*xr)/A
        return [dxr, ddxr, dX, ddX]
    return rhs

def solve_gauge(M, Q, b, l, Wfun, R=None, atolP=1e-25):
    L = l*(l + 1)
    rp = M + np.sqrt(M*M - Q*Q)
    R = R if R is not None else 200*b
    hom = gauge_rhs(M, Q, L, lambda r: 0.0)
    inh = gauge_rhs(M, Q, L, Wfun)
    opts = dict(method='DOP853', rtol=1e-12, atol=1e-300, dense_output=True)
    x0 = (b - rp)*1e-3
    r0 = rp + x0
    # inner homogeneous: analytic at r+ -> start with (value, derivative from the regular branch).
    # For a regular solution the r^4 f y'' term vanishes at r+, which fixes y'(r+) from y(r+):
    f1 = 2*(M*rp - Q*Q)/rp**3
    def reg_start(xr0, X0):
        # leading-order Frobenius: (r^4 f1) x y'' + c y' + d y = 0 at x -> 0 gives c y'(r+) + d y(r+) = 0
        c_r = 2*rp*(rp*rp - Q*Q); d_r = -(L*rp*rp + 2*rp*rp - 4*M*rp + 2*Q*Q); e_r = 2*rp*L
        dxr = -(d_r*xr0 + e_r*X0)/c_r
        if L == 0:
            return [xr0 + dxr*x0, dxr, 0.0, 0.0]
        c_X = 2*rp*(M*rp - Q*Q); d_X = -(L*rp*rp - 2*Q*Q); e_X = 2*rp*(rp*rp - 2*M*rp + Q*Q)
        dX = -(d_X*X0 + e_X*xr0)/c_X
        return [xr0 + dxr*x0, dxr, X0 + dX*x0, dX]
    def scaled(y0):
        # absolute tolerance relative to the size of the initial data (a component that stays
        # exactly zero otherwise stalls the integrator)
        return dict(opts, atol=1e-16*max(abs(v) for v in y0))
    y_a = reg_start(1.0, 0.0)
    ins = [solve_ivp(hom, (r0, b), y_a, **scaled(y_a))]
    if L > 0:
        y_b = reg_start(0.0, 1.0)
        ins.append(solve_ivp(hom, (r0, b), y_b, **scaled(y_b)))
    optsP = dict(opts, atol=atolP)
    pin = solve_ivp(inh, (r0, b), [0.0, 0.0, 0.0, 0.0], **optsP)
    outs = []
    exps = [-l, -l - 2] if L > 0 else [-l]
    for s_ in exps:
        if L > 0:
            c = -2/(s_*(s_ + 1) - L) if (s_*(s_ + 1) - L) != 0 else 0.0
            y0 = [R**s_, s_*R**(s_ - 1), c*R**(s_ + 1), c*(s_ + 1)*R**s_]
        else:
            y0 = [R**s_, s_*R**(s_ - 1), 0.0, 0.0]
        outs.append(solve_ivp(hom, (R, b), y0, **scaled(y0)))
    pout = solve_ivp(inh, (R, b), [0.0, 0.0, 0.0, 0.0], **optsP)
    assert pin.status == 0 and pout.status == 0, (pin.message, pout.message)
    assert all(x.status == 0 for x in ins + outs), [x.message for x in ins + outs]
    n = len(ins)
    idx = [0, 1, 2, 3] if L > 0 else [0, 1]
    Yin = np.array([[sol.y[i, -1] for sol in ins] for i in idx])
    Yout = np.array([[sol.y[i, -1] for sol in outs] for i in idx])
    rhs = np.array([pin.y[i, -1] - pout.y[i, -1] for i in idx])
    if __import__('os').environ.get('DBG') == str(l):
        print('Yin', Yin, '\nYout', Yout, '\npin', pin.y[:, -1], pin.status, '\npout', pout.y[:, -1], pout.status, [s_.status for s_ in ins])
    Mm = np.hstack([Yout, -Yin])
    # scale columns before checking the rank (solutions have very different magnitudes)
    sc = np.linalg.norm(Mm, axis=0); Ms_ = Mm/sc
    sv = np.linalg.svd(Ms_, compute_uv=False)
    if sv[-1]/sv[0] < 1e-9:
        print(f'    l={l}: matching matrix singular (sv ratio {sv[-1]/sv[0]:.1e}): a regular, decaying Lorenz-preserving '
              f'gauge vector exists; using the minimum-norm solution', flush=True)
    c = np.linalg.lstsq(Ms_, rhs, rcond=1e-10)[0]/sc
    cout, cin = c[:n], c[n:]
    def xi(rv):
        if rv > b:
            return pout.sol(rv) + sum(cout[j]*outs[j].sol(rv) for j in range(n))
        return pin.sol(rv) + sum(cin[j]*ins[j].sol(rv) for j in range(n))
    return xi

def run(Mv, Qv, bv, Lmax=30, m=1.0, eps=1e-11):
    M, Q, b = float(Mv), float(Qv), float(bv)
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    fp = lambda r: 2*M/r**2 - 2*Q*Q/r**3
    fpp = lambda r: -4*M/r**3 + 6*Q*Q/r**4
    N0b = np.sqrt(f(b))
    # closed-form l = 0, 1 (from p7): W_l, W_l' on each side
    rs = sp.symbols('r', positive=True)
    Ms, Qs, bs = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(bv)
    Gs = sp.sqrt(Ms**2 - Qs**2); rpl, rmi = Ms + Gs, Ms - Gs
    fbs = 1 - 2*Ms/bs + Qs**2/bs**2
    W0 = (2*m/(bs*sp.sqrt(fbs))*(rs - Ms)/rs, 2*m/(bs*sp.sqrt(fbs))*(bs - Ms)/rs)
    pref = sp.sqrt(3*sp.pi)*m/Gs**3/sp.sqrt(fbs)*(bs - rmi)/bs*(rs - rmi)/rs*sp.sqrt(sp.Rational(3, 4)/sp.pi)
    W1 = (pref*(2*Gs*(bs - Ms) - (bs - rpl)*(bs - rmi)*sp.log((bs - rmi)/(bs - rpl)))*(rs - rpl)/(bs - rmi),
          pref*(2*Gs*(rs - Ms) - (rs - rpl)*(rs - rmi)*sp.log((rs - rmi)/(rs - rpl)))*(bs - rpl)/(rs - rmi))
    lowW = {l: [(sp.lambdify(rs, e, 'numpy'), sp.lambdify(rs, sp.diff(e, rs), 'numpy')) for e in W] for l, W in [(0, W0), (1, W1)]}
    rows = []
    t0 = time.time()
    for l in range(0, Lmax + 1):
        if l <= 1:
            Wf = lambda r, l=l: lowW[l][0 if r < b else 1][0](r)
            dWf = lambda r, l=l: lowW[l][0 if r < b else 1][1](r)
        else:
            sm = StaticMode(Mv, Qv, bv, l, m=m)
            Nl = np.sqrt((2*l + 1)/(4*np.pi))
            Wf = lambda r, sm=sm, Nl=Nl: sm.fields(r)['K']*Nl
            dWf = lambda r, sm=sm, Nl=Nl: sm.dfields(r)['dK']*Nl
        xi = solve_gauge(M, Q, b, l, Wf)
        vals = {}
        for side in (+1, -1):
            rr = b + side*eps
            W, dW = Wf(rr), dWf(rr)
            xr, dxr = xi(rr)[0], xi(rr)[1]
            P = (M*rr - Q*Q)/(2*rr*Q)*W
            dP = (Q*Q/(2*rr*rr*Q))*W + (M*rr - Q*Q)/(2*rr*Q)*dW
            Nv = -np.sqrt(f(rr))*W/2 + np.sqrt(f(rr))*fp(rr)*xr/2
            dNv = (-fp(rr)/(4*np.sqrt(f(rr))))*W - np.sqrt(f(rr))*dW/2 \
                  + (fp(rr)**2/(4*np.sqrt(f(rr))) + np.sqrt(f(rr))*fpp(rr)/2)*xr + np.sqrt(f(rr))*fp(rr)*dxr/2
            Pv = P - f(rr)*xr*Q/rr**2
            dPv = dP - (fp(rr)*Q/rr**2 - 2*f(rr)*Q/rr**3)*xr - f(rr)*Q/rr**2*dxr
            vals[side] = (Nv, Pv, dNv, dPv, xr, dxr)
        print(f'    l={l} done {time.time() - t0:.0f}s', flush=True)
        rows.append(dict(l=l, N=(vals[1][0] + vals[-1][0])/2, dN=(vals[1][2] + vals[-1][2])/2, dP=(vals[1][3] + vals[-1][3])/2,
                         Njump=vals[1][0] - vals[-1][0], dNjump=vals[1][2] - vals[-1][2], xr=vals[1][4], xrjump=vals[1][4] - vals[-1][4],
                         dxrjump=vals[1][5] - vals[-1][5]))
    print(f'  modes 0..{Lmax} in {time.time() - t0:.0f}s', flush=True)
    return rows, dict(M=M, Q=Q, b=b, m=m, f=f, N0b=N0b, q=(M*b - Q*Q)/(Q*b*N0b)*m)

if __name__ == '__main__':
    Lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rows, P = run(1, '0.6', 7, Lmax=Lmax)
    for r_ in rows[:4] + rows[-3:]:
        print(f"  l={r_['l']:2d}  N={r_['N']:.6e}  dN={r_['dN']:.6e}  dP={r_['dP']:.6e}  xi_r(b)={r_['xr']:.3e}  "
              f"jumps: N {r_['Njump']:.1e} dN {r_['dNjump']:.1e} xr {r_['xrjump']:.1e} xr' {r_['dxrjump']:.1e}", flush=True)
    ls = [r_['l'] for r_ in rows]
    SN, BN, _ = regularize([r_['N'] for r_ in rows], ls)
    SdN, BdN, _ = regularize([r_['dN'] for r_ in rows], ls)
    SdP, BdP, _ = regularize([r_['dP'] for r_ in rows], ls)
    M, Q, b, q, m, N0b, f = P['M'], P['Q'], P['b'], P['q'], P['m'], P['N0b'], P['f']
    print(f'  Lorenz-gauge B: N {BN:.10e}, dN {BdN:.10e}, dPhi {BdP:.10e}')
    print(f'  regularized (before charge mode): dN^R = {SN:.6e}, dN^R\' = {SdN:.6e}, dPhi^R\' = {SdP:.6e}')
    G2 = M*M - Q*Q
    aQ = q*G2/(M*b - Q*Q)          # the hole's charge is gauge invariant: same l = 0 flux as in route A
    dsq = lambda r: (Q/r**2)/np.sqrt(f(r))
    d2 = lambda r: (-2*Q/r**3)/np.sqrt(f(r)) - (Q/r**2)*(2*M/r**2 - 2*Q*Q/r**3)/(2*f(r)**1.5)
    dN = SN + aQ*dsq(b); dNp = SdN + aQ*d2(b); dPp = SdP - aQ/b**2
    N0p = (2*M/b**2 - 2*Q*Q/b**3)/(2*N0b); P0p = -Q/b**2
    lnr = lambda r: np.log(abs(((2*M/r**2 - 2*Q*Q/r**3)/(2*np.sqrt(f(r))))/(-Q/r**2)))
    hh = 1e-5; dln = (lnr(b + hh) - lnr(b - hh))/(2*hh)
    C = dNp/N0p - dPp/P0p - dln*dN/N0p
    target = -M**2*b**2*q*(M*M - Q*Q)/(Q*(M*b - Q*Q)**3)
    print(f'  C_own (Lorenz gauge) = {C:.10e},  eq. (3.19) = {target:.10e},  rel diff {abs(C/target - 1):.1e}')
