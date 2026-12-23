"""Parallel, faster version of the static mode-sum calculation (routes A and B of Sec. 3.7.5).

Changes relative to p7_route_a.py / p9_route_b.py (same method otherwise):
 * each l is an independent task (both routes), distributed over worker processes;
 * route B: the gauge-vector ODE is integrated from R_g = Rg_fac * b instead of 200 b.  Cutting the
   source beyond R_g changes xi near the particle only by a homogeneous solution, which is smooth there
   and leaves the invariant C_own unchanged (it only affects the convergence of the l-sum, by a factor
   ~ (b/R_g)^l);
 * route B: the absolute tolerance of the particular solutions scales with the size of the source
   (the fixed 1e-25 stalled the integration at Q = 0.9, b = 14);
Usage: python static_parallel.py Q b [Lmax] [nproc]"""
import sys, time, numpy as np, warnings
from multiprocessing import Pool
warnings.filterwarnings('ignore')

def mode_task(args):
    Mv, Qv, bv, l, m, Rg_fac, eps = args
    import warnings; warnings.filterwarnings('ignore')
    import numpy as np, sympy as sp
    from static_fast import StaticMode
    from p9_route_b import solve_gauge
    M, Q, b = float(Mv), float(Qv), float(bv)
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    fp = lambda r: 2*M/r**2 - 2*Q*Q/r**3
    fpp = lambda r: -4*M/r**3 + 6*Q*Q/r**4
    t0 = time.time()
    if l <= 1:
        rs = sp.symbols('r', positive=True)
        Ms, Qs, bs = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(bv)
        Gs = sp.sqrt(Ms**2 - Qs**2); rpl, rmi = Ms + Gs, Ms - Gs
        fbs = 1 - 2*Ms/bs + Qs**2/bs**2
        if l == 0:
            W = (2*m/(bs*sp.sqrt(fbs))*(rs - Ms)/rs, 2*m/(bs*sp.sqrt(fbs))*(bs - Ms)/rs)
        else:
            pref = sp.sqrt(3*sp.pi)*m/Gs**3/sp.sqrt(fbs)*(bs - rmi)/bs*(rs - rmi)/rs*sp.sqrt(sp.Rational(3, 4)/sp.pi)
            W = (pref*(2*Gs*(bs - Ms) - (bs - rpl)*(bs - rmi)*sp.log((bs - rmi)/(bs - rpl)))*(rs - rpl)/(bs - rmi),
                 pref*(2*Gs*(rs - Ms) - (rs - rpl)*(rs - rmi)*sp.log((rs - rmi)/(rs - rpl)))*(bs - rpl)/(rs - rmi))
        Wl = [(sp.lambdify(rs, e, 'numpy'), sp.lambdify(rs, sp.diff(e, rs), 'numpy')) for e in W]
        Wf = lambda r, side=None: Wl[(0 if r < b else 1) if side is None else (1 if side == 1 else 0)][0](r)
        dWf = lambda r, side=None: Wl[(0 if r < b else 1) if side is None else (1 if side == 1 else 0)][1](r)
    else:
        sm = StaticMode(Mv, Qv, bv, l, m=m)
        Nl = np.sqrt((2*l + 1)/(4*np.pi))
        Wf = lambda r, side=None: sm.fields(r, side)['K']*Nl
        dWf = lambda r, side=None: sm.dfields(r, side)['dK']*Nl
    scale = abs(Wf(b))*M*b + 1e-300
    xi = solve_gauge(M, Q, b, l, Wf, R=Rg_fac*b, atolP=1e-16*scale)
    vals = {}
    for side in (+1, -1):
        # one-sided values exactly at r = b (an earlier version used b +- eps, which added eps * [jump] to the
        # side average, i.e. a spurious C/(l+1/2)-type term ~ eps in each mode; the mode sum then drifted with L)
        rr = b
        W, dW = Wf(rr, side), dWf(rr, side)
        xr, dxr = xi(rr)[0], xi(rr)[1]
        sf = np.sqrt(f(rr))
        P = (M*rr - Q*Q)/(2*rr*Q)*W
        dP = (Q*Q/(2*rr*rr*Q))*W + (M*rr - Q*Q)/(2*rr*Q)*dW
        NA = -sf*W/2; dNA = -fp(rr)/(4*sf)*W - sf*dW/2
        NB = NA + sf*fp(rr)*xr/2
        dNB = dNA + (fp(rr)**2/(4*sf) + sf*fpp(rr)/2)*xr + sf*fp(rr)*dxr/2
        dPB = dP - (fp(rr)*Q/rr**2 - 2*f(rr)*Q/rr**3)*xr - f(rr)*Q/rr**2*dxr
        vals[side] = (NA, dNA, dP, NB, dNB, dPB)
    av = lambda k: (vals[1][k] + vals[-1][k])/2
    return dict(l=l, A=dict(N=av(0), dN=av(1), dP=av(2)), B=dict(N=av(3), dN=av(4), dP=av(5)), time=time.time() - t0)

def run_point(Mv, Qv, bv, Lmax=30, nproc=4, m=1.0, Rg_fac=3.0, eps=1e-11):
    from p10_scan import cown, hole_charge_change
    t0 = time.time()
    with Pool(nproc) as pool:
        rows = pool.map(mode_task, [(Mv, Qv, bv, l, m, Rg_fac, eps) for l in range(Lmax + 1)])
    rows.sort(key=lambda r_: r_['l'])
    M, Q, b = float(Mv), float(Qv), float(bv)
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    P = dict(M=M, Q=Q, b=b, f=f)
    aQ = -hole_charge_change(M, Q, b, m)
    out = {}
    for route in 'AB':
        rr = [dict(l=r_['l'], **r_[route]) for r_ in rows]
        out[route] = cown(rr, P, aQ)
    q = (M*b - Q*Q)/(Q*b*np.sqrt(f(b)))*m
    target = -M**2*b**2*q*(M*M - Q*Q)/(Q*(M*b - Q*Q)**3)
    return dict(CA=out['A'], CB=out['B'], target=target, wall=time.time() - t0,
                cpu=sum(r_['time'] for r_ in rows), max_mode=max(r_['time'] for r_ in rows), rows=rows)

if __name__ == '__main__':
    Qv, bv = sys.argv[1], sys.argv[2]
    Lmax = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 4      # the machine is shared: at most 4 processes by default
    res = run_point(1, Qv, bv, Lmax=Lmax, nproc=nproc)
    print(f'Q={Qv} b={bv} L={Lmax} nproc={nproc}: C_A={res["CA"]:.10e} C_B={res["CB"]:.10e} target={res["target"]:.10e} '
          f'relA={abs(res["CA"]/res["target"]-1):.1e} relB={abs(res["CB"]/res["target"]-1):.1e}  '
          f'wall {res["wall"]:.0f}s, cpu {res["cpu"]:.0f}s, slowest mode {res["max_mode"]:.0f}s', flush=True)
