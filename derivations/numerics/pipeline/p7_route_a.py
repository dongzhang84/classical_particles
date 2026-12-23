"""Route A (gauge of the closed form): mode-sum regularization of the static configuration.
l >= 2: numerical RW-gauge modes (static_fast.StaticMode).  l = 0, 1: Legendre components of the
closed form (BGR's conformally flat gauge, which coincides with RW for l >= 2).
Per mode, at the particle: value dN_l(b), and the average of the one-sided radial derivatives of
dN_l and dPhi_l (the average removes the +-A(2l+1) term).  Regularization: subtract the large-l
constant B (fitted together with the standard 1/((2l-1)(2l+3)) tail), sum, add the tail estimate.
Then fix the hole's charge with the l = 0 flux and add the RN charge mode, and evaluate
C_own = dN'/N0' - dPhi'/Phi0' - (ln(N0'/Phi0'))' dN/N0' at r = b; compare with eq. (3.19)."""
import numpy as np, warnings, sys, time
warnings.filterwarnings('ignore')
from scipy.integrate import quad
from scipy.special import eval_legendre
from static_fast import StaticMode

def run(Mv, Qv, bv, Lmax=40, h=None, m=1.0):
    h = h if h is not None else float(__import__("os").environ.get("HSTEP", "1e-4"))
    M, Q, b = float(Mv), float(Qv), float(bv)
    G2 = M*M - Q*Q
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    fb = f(b); N0b = np.sqrt(fb)
    q = (M*b - Q*Q)/(Q*b*N0b)*m
    def Wcf(r, x):
        N_ = (r - M)*(b - M) - G2*x
        D_ = np.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*x - G2*(1 - x*x))
        return 2*m/(b*r*N0b)*N_/D_
    def Wl_cf(l, r):
        return (2*l + 1)/2*quad(lambda x: Wcf(r, x)*eval_legendre(l, x), -1, 1, points=[0.9, 0.99, 0.999, 0.9999],
                                limit=800, epsabs=0, epsrel=1e-12)[0]
    # l = 0, 1 of the closed form: BGR's analytic solutions in the conformally flat gauge,
    # as P_l coefficients (BGR expand in Y_l0: multiply by Y_l0(theta=0)); checked against the
    # Legendre projection of the closed form below.
    import sympy as sp
    rs = sp.symbols('r', positive=True)
    Ms, Qs, bs = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(bv)
    Gs = sp.sqrt(Ms**2 - Qs**2); rpl, rmi = Ms + Gs, Ms - Gs
    fbs = 1 - 2*Ms/bs + Qs**2/bs**2
    W0in = 2*m/(bs*sp.sqrt(fbs))*(rs - Ms)/rs
    W0out = 2*m/(bs*sp.sqrt(fbs))*(bs - Ms)/rs
    pref = sp.sqrt(3*sp.pi)*m/Gs**3/sp.sqrt(fbs)*(bs - rmi)/bs*(rs - rmi)/rs*sp.sqrt(sp.Rational(3, 4)/sp.pi)
    W1in = pref*(2*Gs*(bs - Ms) - (bs - rpl)*(bs - rmi)*sp.log((bs - rmi)/(bs - rpl)))*(rs - rpl)/(bs - rmi)
    W1out = pref*(2*Gs*(rs - Ms) - (rs - rpl)*(rs - rmi)*sp.log((rs - rmi)/(rs - rpl)))*(bs - rpl)/(rs - rmi)
    fs = 1 - 2*Ms/rs + Qs**2/rs**2
    def pack(W):
        dN = -sp.sqrt(fs)*W/2; dP = (Ms*rs - Qs**2)/(2*rs*Qs)*W
        return [sp.lambdify(rs, e, 'numpy') for e in (dN, dP, sp.diff(dN, rs), sp.diff(dP, rs), W)]
    low = {0: (pack(W0in), pack(W0out)), 1: (pack(W1in), pack(W1out))}
    for l in (0, 1):
        for rt, side in ((b - 1.3, 0), (b + 2.1, 1)):
            print(f'  check l={l} r={rt}: analytic W_l {low[l][side][4](rt):.12e}  projection {Wl_cf(l, rt):.12e}', flush=True)
    rows = []
    t0 = time.time()
    eps = 1e-11
    for l in range(0, Lmax + 1):
        if l <= 1:
            vin = [fn(b) for fn in low[l][0][:4]]; vout = [fn(b) for fn in low[l][1][:4]]
            Nm, Pm, dNm, dPm = vin; Np, Pp, dNp, dPp = vout
        else:
            sm = StaticMode(Mv, Qv, bv, l, m=m)
            Nl = np.sqrt((2*l + 1)/(4*np.pi))
            out = {}
            for side in (+1, -1):
                rr = b + side*eps
                g = sm.fields(rr); dg = sm.dfields(rr); fr = f(rr)
                fpr = 2*M/rr**2 - 2*Q*Q/rr**3
                Nv = -g['Htt']/(2*np.sqrt(fr))*Nl
                dNv = (-dg['dHtt']/(2*np.sqrt(fr)) + g['Htt']*fpr/(4*fr**1.5))*Nl
                out[side] = (Nv, -g['at']*Nl, dNv, -dg['dat']*Nl)
            Nm, Pm, dNm, dPm = out[-1]; Np, Pp, dNp, dPp = out[+1]
        rows.append(dict(l=l, N=(Np + Nm)/2, Njump=Np - Nm, dN=(dNp + dNm)/2, dNjump=dNp - dNm,
                         dP=(dPp + dPm)/2, dPjump=dPp - dPm))
    print(f'  modes 0..{Lmax} computed in {time.time() - t0:.0f}s', flush=True)
    return rows, dict(M=M, Q=Q, b=b, q=q, m=m, f=f, N0b=N0b)

def regularize(vals, ls, nfit=12):
    """sum_l (v_l - B) with B and the tail from a fit v_l = B + c1/((2l-1)(2l+3)) + c2/((2l-3)(2l-1)(2l+3)(2l+5))."""
    ls = np.array(ls, dtype=float); v = np.array(vals)
    sel = ls >= ls.max() - nfit + 1
    X = np.vstack([np.ones(sel.sum()), 1/((2*ls[sel] - 1)*(2*ls[sel] + 3)),
                   1/((2*ls[sel] - 3)*(2*ls[sel] - 1)*(2*ls[sel] + 3)*(2*ls[sel] + 5))]).T
    B, c1, c2 = np.linalg.lstsq(X, v[sel], rcond=None)[0]
    L = ls.max()
    # both fitted terms sum to zero over l >= 0: the tail is exactly minus the partial sum (an earlier version
    # truncated the tail at L + 200000, missing ~c1/(4*200000))
    lt = np.arange(0, L + 1, dtype=float)
    tail = -np.sum(c1/((2*lt - 1)*(2*lt + 3)) + c2/((2*lt - 3)*(2*lt - 1)*(2*lt + 3)*(2*lt + 5)))
    return np.sum(v - B) + tail, B, (c1, c2)

if __name__ == '__main__':
    for (Mv, Qv, bv) in [(1, '0.6', 7)]:
        rows, P = run(Mv, Qv, bv, Lmax=int(sys.argv[1]) if len(sys.argv) > 1 else 40)
        ls = [r_['l'] for r_ in rows]
        for key in ['N', 'dN', 'dP']:
            print(f'  {key}: last terms', ', '.join(f"{r_[key]:.6e}" for r_ in rows[-4:]))
        SN, BN, _ = regularize([r_['N'] for r_ in rows], ls)
        SdN, BdN, _ = regularize([r_['dN'] for r_ in rows], ls)
        SdP, BdP, _ = regularize([r_['dP'] for r_ in rows], ls)
        M, Q, b, q, m, N0b = P['M'], P['Q'], P['b'], P['q'], P['m'], P['N0b']
        print(f'  B parameters: N {BN:.10e} (guess -m sqrt(f_b)/b = {-m*N0b/b:.10e}), dN {BdN:.10e}, dPhi {BdP:.10e}')
        print(f'  regularized closed-form-gauge part: dN^R = {SN:.3e}, dN^R\' = {SdN:.3e}, dPhi^R\' = {SdP:.3e}')
        # l = 0 charge of the hole from the l = 0 mode inside: dQ_BH = Q W0 - r^2 P0'  (P_0 = dPhi_0)
        G2 = M*M - Q*Q
        r0 = (1.8 + b)/2 if Qv == '0.6' else (M + np.sqrt(G2) + b)/2
        from scipy.integrate import quad as _q
        # charge of the hole from the l = 0 mode (Gauss flux through r = r0 between hole and particle):
        # dQ = Q W_0 - r^2 dPhi_0'   with W_0 = -2 dN_0/sqrt(f) the angular average of W
        Kc = m/(b*N0b)
        def W0(r):
            return 0.5*_q(lambda x: (lambda N_, D_: 2*m/(b*r*N0b)*N_/D_)((r - M)*(b - M) - G2*x,
                       np.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*x - G2*(1 - x*x))), -1, 1, epsrel=1e-13)[0]
        P0 = lambda r: (M*r - Q*Q)/(2*r*Q)*W0(r)
        hq = 1e-4
        dP0 = (-P0(r0 + 2*hq) + 8*P0(r0 + hq) - 8*P0(r0 - hq) + P0(r0 - 2*hq))/(12*hq)
        dQBH = Q*W0(r0) - r0**2*dP0
        print(f'  hole charge change from the l = 0 mode: {dQBH:.12e}  (analytic -q G2/(Mb-Q^2) = {-q*G2/(M*b - Q*Q):.12e})')
        aQ = -dQBH
        f = P['f']
        dsqrtf_dQ = lambda r: (Q/r**2)/np.sqrt(f(r))
        d2 = lambda r: (-2*Q/r**3)/np.sqrt(f(r)) - (Q/r**2)*(2*M/r**2 - 2*Q*Q/r**3)/(2*f(r)**1.5)
        dN = SN + aQ*dsqrtf_dQ(b); dNp = SdN + aQ*d2(b); dPp = SdP - aQ/b**2
        N0p = (2*M/b**2 - 2*Q*Q/b**3)/(2*N0b); P0p = -Q/b**2
        lnr = lambda r: np.log(abs(((2*M/r**2 - 2*Q*Q/r**3)/(2*np.sqrt(f(r))))/(-Q/r**2)))
        hh = 1e-5; dln = (lnr(b + hh) - lnr(b - hh))/(2*hh)
        C = dNp/N0p - dPp/P0p - dln*dN/N0p
        target = -M**2*b**2*q*(M*M - Q*Q)/(Q*(M*b - Q*Q)**3)
        print(f'  C_own from mode sum = {C:.10e},  eq. (3.19) = {target:.10e},  rel diff {abs(C/target - 1):.1e}')
