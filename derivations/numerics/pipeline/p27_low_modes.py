"""Sec. 4.4: the l = 0 and l = 1 (odd, m = 0) modes of a circular orbit, static parts, from our field equations.
l = 0, gauge K = 0, unknowns Htt, Hrr, a_t (coefficients of Y00).  Static field equations (Sec. 2.1, L = 0):
  Qtt:  f/r Hrr' - (4Q^2 - r(4M + 2r))/(2r^4) Hrr - Q^2/(r^4 f^2) Htt - 2Q/(r^2 f) at' = S_Qtt delta
  Qrr: -f/r Htt' - f^2/r^2 Hrr - (2Q^2 - 4Mr)/(2r^4) Htt + 2fQ/r^2 at'               = 0
  Jt:   at'' + 2at'/r + Q/(2r^2 f) Htt' - fQ/(2r^2) Hrr' + Q(Q^2 - Mr)/(r^5 f^2)(Htt + f^2 Hrr) = S_Jt delta
Homogeneous solutions: time rescaling Htt = f, at = +Q/(2r) (t -> (1 - 1/2) t also rescales A_t = -Q/r); constant potential at = 1; mass change Htt = 2/r, Hrr = 2/(r f^2);
charge change Htt = -2Q/r^2, Hrr = -2Q/(r^2 f^2), at = -1/r.  Convention: the hole keeps its own mass and charge
(inside only the two pure-gauge solutions); outside, Htt -> 0 and at -> 0.  Jumps: [Htt] = 0, [at] = 0,
[Hrr] = r0 S_Qtt / f0, [at'] = S_Jt + f0 Q [Hrr] / (2 r0^2)  (the Qflat equation is then a consistency check).
l = 1 odd, m = 0, gauge h_r = 0, unknowns h_t, a_odd (coefficients of X_A):
  Pt:      ht'' - 2 ht/r^2 + 4Q ao'/r^2 = S_Pt delta
  Maxwell: f ao'' + 2(Mr - Q^2)/r^3 ao' - 2 ao/r^2 + Q ht'/r^2 - 2Q ht/r^3 = -S_Jflat delta   (BO (2.22) with the sign fixed)
Homogeneous: rigid rotation ht = r^2; Kerr-Newman spin ht = (2Mr - Q^2)/r^2, ao = -Q/r; a third solution regular at
the horizon (magnetic, ~ r^2 at large r) and a fourth decaying one (magnetic dipole).  Convention: the hole keeps
zero Komar angular momentum; outside, no rotation and no uniform field at infinity."""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from p16_circ_sources import source_modes, orbit

def l0_mode(M, Q, r0, qm, model='C'):
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    Y00 = 1/np.sqrt(4*np.pi)
    dens_m = 1.0/(ut*r0**2); dens_q = qm/(ut*r0**2)          # same projections as p16 (eq. circsrc), l = 0
    SQtt = 8*np.pi*dens_m*ut*ut*Y00; SJt = 4*np.pi*dens_q*ut*Y00; SQflat = 8*np.pi*r0**2*dens_m*uph*uph*Y00
    if model == 'B':
        # Maxwell on the fixed background: at'' + 2 at'/r = S_Jt delta; inside const c, outside -dQ/r
        dQ = -SJt*r0**2              # [at'] = dQ/r0^2 = S_Jt  ->  outside at = -dQ/r with dQ = -S_Jt r0^2 ... sign below
        # continuity: c = -dQ_out/r0 ; jump: at'(r0+) - 0 = dQ_out/r0^2 = SJt
        dQo = SJt*r0**2; c = -dQo/r0
        at0 = c
        return dict(z=qm*ut*at0*Y00, Htt=0.0, at=at0, dM=0.0, dQ=dQo*Y00*np.sqrt(4*np.pi)*Y00)
    # unknowns: alpha (inside Htt = alpha f), c (inside at = c), dM, dQ (outside)
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    def outside(r, dM, dQ):
        Htt = 2*dM/r - 2*Q*dQ/r**2; Hrr = (2*dM/r - 2*Q*dQ/r**2)/f(r)**2; at = -dQ/r; dat = dQ/r**2
        return Htt, Hrr, at, dat
    Hrr_j = r0*SQtt/f0
    # inside: Htt = alpha f, at = c + alpha Q/(2r);  outside: dM, dQ solutions
    # [Htt] = 0 and [Hrr] = Hrr_j with Hrr_out = Htt_out/f^2 give alpha = f0 Hrr_j
    alpha = f0*Hrr_j
    # [at'] : dQ/r0^2 + alpha Q/(2 r0^2) = SJt + f0 Q Hrr_j/(2 r0^2)   (Gauss's law across the orbit)
    dQ = r0**2*SJt + f0*Q*Hrr_j/2 - alpha*Q/2
    # [Htt] = 0: 2 dM/r0 - 2 Q dQ/r0^2 = alpha f0
    dM = (alpha*f0 + 2*Q*dQ/r0**2)*r0/2
    # [at] = 0: -dQ/r0 = c + alpha Q/(2 r0)
    c = -dQ/r0 - alpha*Q/(2*r0)
    Htt0 = alpha*f0; at0 = c + alpha*Q/(2*r0)
    # consistency: Qflat jump  -[Htt'] - f0 (r0 - M)/r0^2 [Hrr] = S_Qflat
    Htt_o, Hrr_o, at_o, dat_o = outside(r0, dM, dQ)
    dHtt_out = 2*dM*(-1/r0**2) + 4*Q*dQ/r0**3
    dHtt_in = alpha*(2*M/r0**2 - 2*Q*Q/r0**3)
    qflat = -(dHtt_out - dHtt_in) - f0*(r0 - M)/r0**2*Hrr_j
    z = (0.5*ut*ut*Htt0 + qm*ut*at0)*Y00
    return dict(z=z, Htt=Htt0, at=at0, dM=dM*Y00, dQ=dQ*Y00, qflat_check=(qflat, SQflat))

if __name__ == '__main__':
    for (M, Q, r0, qm) in [(1.0, 0.0, 10.0, 0.0), (1.0, 0.6, 8.0, 0.5), (1.0, 0.9, 8.0, -0.5)]:
        res = l0_mode(M, Q, r0, qm)
        ut, uph, Om, f0 = orbit(M, Q, r0, qm)
        E = f0*ut + qm*Q/r0
        print(f'Q={Q} r0={r0} q/m={qm}: l=0 z = {res["z"]:.12e}; outside dM = {res["dM"]:.12f} (m E = {E:.12f}), '
              f'dQ = {res["dQ"]:.12f} (q = {qm}); Qflat jump {res["qflat_check"][0]:.10e} vs source {res["qflat_check"][1]:.10e}')


def _horizon_series(M, Q, N=10, model='C'):
    """Power series about r+ of the static l = 1 odd solutions regular at the horizon (3 free data a0, a1, b0)."""
    x = sp.symbols('x'); rp = M + sp.sqrt(M*M - Q*Q)
    a = sp.symbols(f'a0:{N + 1}'); b = sp.symbols(f'b0:{N + 1}')
    rr = rp + x
    ht = sum(a[k]*x**k for k in range(N + 1)) if model != 'B' else 0*x
    ao = sum(b[k]*x**k for k in range(N + 1))
    d = lambda e, n=1: sp.diff(e, x, n)
    E1 = sp.expand(rr**4*d(ht, 2) - 2*rr**2*ht + 4*Q*rr**2*d(ao))
    E2 = sp.expand(rr**3*(rr**2 - 2*M*rr + Q*Q)*d(ao, 2) + 2*rr**2*(M*rr - Q*Q)*d(ao) - 2*rr**3*ao + Q*rr**3*d(ht) - 2*Q*rr**2*ht)
    unknowns = list(a[2:]) + list(b[1:]) if model != 'B' else list(b[1:])
    eqs = ([E1.coeff(x, k) for k in range(N - 1)] if model != 'B' else []) + [E2.coeff(x, k) for k in range(N)]
    sol = sp.solve(eqs, unknowns, dict=True)[0]
    basis = []
    frees = ({a[0]: 1, a[1]: 0, b[0]: 0}, {a[0]: 0, a[1]: 1, b[0]: 0}, {a[0]: 0, a[1]: 0, b[0]: 1}) if model != 'B' else ({b[0]: 1},)
    for free in frees:
        A = [float(sp.N(sp.sympify(sol.get(a[k], a[k])).subs(free))) for k in range(N + 1)] if model != 'B' else [0.0]*(N + 1)
        B = [float(sp.N(sp.sympify(sol.get(b[k], b[k])).subs(free))) for k in range(N + 1)]
        basis.append((A, B))
    return float(rp), basis

def l1odd_mode(M, Q, r0, qm, model='C'):
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    L = 2.0
    Yth = -np.sqrt(3/(4*np.pi))                   # d_th Y10 at the equator = X_phi
    dens_m = 1.0/(ut*r0**2); dens_q = qm/(ut*r0**2)
    SPt = 16*np.pi*r0**2/L*dens_m*ut*uph*Yth
    SJf = 4*np.pi*r0**2/L*dens_q*uph*Yth
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    def rhs(r, y):
        ht, dht, ao, dao = y
        if model == 'B':
            ht = dht = 0.0
        dd_ht = 2*ht/r**2 - 4*Q*dao/r**2
        dd_ao = (-2*(M*r - Q*Q)/r**3*dao + 2*ao/r**2 - Q*dht/r**2 + 2*Q*ht/r**3)/f(r)
        if model == 'B':
            dd_ht = 0.0
        return [dht, dd_ht, dao, dd_ao]
    opts = dict(method='DOP853', rtol=1e-13, atol=1e-16)
    rp, basis = _horizon_series(M, Q, model=model)
    xs = 0.02*min(r0 - rp, rp)               # well inside the radius of convergence (distance r+ to r = 0)
    ins = []
    for (A, B) in basis:
        ht = sum(A[k]*xs**k for k in range(len(A))); dht = sum(k*A[k]*xs**(k - 1) for k in range(1, len(A)))
        ao = sum(B[k]*xs**k for k in range(len(B))); dao = sum(k*B[k]*xs**(k - 1) for k in range(1, len(B)))
        komar = rp*A[1] - 2*A[0]                       # r ht' - 2 ht at r+ (Komar J of the hole, up to a factor)
        sol = solve_ivp(rhs, (rp + xs, r0), [ht, dht, ao, dao], **opts)
        ins.append((sol.y[:, -1], komar))
    R = 2000*r0
    outs = []
    starts = [[0.0, 0.0, 1/R, -1/R**2]]                                  # magnetic dipole ~ 1/r
    if model != 'B':
        starts.append([2*M/R - Q*Q/R**2, -2*M/R**2 + 2*Q*Q/R**3, -Q/R, Q/R**2])   # Kerr-Newman spin (exact)
    for y0 in starts:
        sol = solve_ivp(rhs, (R, r0), y0, **opts)
        outs.append(sol.y[:, -1])
    jump = np.array([0.0, SPt, 0.0, -SJf/f0])
    if model == 'B':
        (yi, _), = ins
        Mm = np.array([[outs[0][2], -yi[2]], [outs[0][3], -yi[3]]])
        co, ci = np.linalg.solve(Mm, jump[2:])
        y_out = co*outs[0]; y_in = ci*yi
    else:
        # interior: combinations of the three regular solutions with zero Komar J at the horizon
        (y1, k1), (y2, k2), (y3, k3) = ins
        v = [y1 - k1/k2*y2, y3 - k3/k2*y2] if abs(k2) > 0 else None
        Mm = np.array([[outs[0][i], outs[1][i], -v[0][i], -v[1][i]] for i in range(4)])
        c = np.linalg.solve(Mm, jump)
        y_out = c[0]*outs[0] + c[1]*outs[1]; y_in = c[2]*v[0] + c[3]*v[1]
    zs = []
    for y in (y_out, y_in):
        zs.append(0.5*ut*ut*2*Om*y[0]*Yth + qm*ut*Om*y[2]*Yth)
    return dict(z_out=zs[0], z_in=zs[1], ht0=y_out[0], ao0=y_out[2], spin_out=(c[1] if model != 'B' else 0.0),
                y_out=y_out, y_in=y_in)

if __name__ == '__main__':
    print('l = 1 odd (m = 0):')
    for (M, Q, r0, qm) in [(1.0, 0.0, 10.0, 0.0), (1.0, 0.6, 8.0, 0.5), (1.0, 0.9, 8.0, -0.5)]:
        for model in ('C', 'B'):
            res = l1odd_mode(M, Q, r0, qm, model)
            ut, uph, Om, f0 = orbit(M, Q, r0, qm)
            Lz = r0*r0*uph
            print(f'  {model} Q={Q} r0={r0} q/m={qm}: z+ = {res["z_out"]:.12e}, z- = {res["z_in"]:.12e}; '
                  f'outside spin coefficient {res["spin_out"]:.10f}, orbital m u_phi = {Lz:.10f}')
