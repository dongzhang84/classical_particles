"""Sec. 4.5: radial self-force of equation C (and B) on circular orbits, mode sum over one-sided RW-gauge fields.
Per (l, m) the force is f0 Y_lm (even) or f1 D_lm (odd); D_lm is re-expanded into scalar modes j (as in p32);
the two one-sided sums are averaged, B is fitted at large j (no analytic B is known for the coupled problem),
and a C/(j+1/2) term is fitted as a diagnostic: it must vanish if the RW-to-Lorenz gauge vector is bounded at the
particle.  Low modes: l = 0 closed form (K = 0 gauge), l = 1, m = 0 odd from p27, l = 1, m = +-1 from the solver."""
import sys, numpy as np
from multiprocessing import Pool
from scipy.special import sph_harm_y
from p16_circ_sources import source_modes, orbit
from circ_modes import CircMode
from circ_force import field_derivs, Fr_from_components
from p27_low_modes import l1odd_mode
import p28_redshift_total as P

_cache = {}
def fd(M, Q, l, par, model):
    k = (M, Q, l, par, model)
    if k not in _cache:
        _cache[k] = field_derivs(M, Q, l, par, model)
    return _cache[k]

def mode_task(args):
    M, Q, r0, qm, l, m, model = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']
    cm = CircMode(M, Q, r0, l, m, w, S, model=model)
    fl = fd(M, Q, l, cm.parity, model)
    out = {}
    for side, y in (('+', cm.y_out), ('-', cm.y_in)):
        comp = {k: complex(fn(r0, w, *y)) for k, fn in fl.items()}
        out[side] = Fr_from_components(M, Q, r0, qm, 1.0, m, w, comp, cm.parity, o['ut'], o['uph'])
    return l, m, cm.parity, out

def low_l0(M, Q, r0, qm, model):
    """coefficient of Y00 of F^r on each side, l = 0 (K = 0 gauge)."""
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    Y00 = 1/np.sqrt(4*np.pi)
    dens_m = 1.0/(ut*r0**2); dens_q = qm/(ut*r0**2)
    SQtt = 8*np.pi*dens_m*ut*ut*Y00; SJt = 4*np.pi*dens_q*ut*Y00
    f = lambda r: 1 - 2*M/r + Q*Q/r**2; fp = lambda r: 2*M/r**2 - 2*Q*Q/r**3
    if model == 'B':
        dQ = r0**2*SJt
        sides = {'+': dict(Htt=0, dHtt=0, Htr=0, Hrr=0, K=0, dK=0, dat=dQ/r0**2, ar=0),
                 '-': dict(Htt=0, dHtt=0, Htr=0, Hrr=0, K=0, dK=0, dat=0.0, ar=0)}
    else:
        Hrr_j = r0*SQtt/f(r0); alpha = f(r0)*Hrr_j
        dQ = r0**2*SJt + f(r0)*Q*Hrr_j/2 - alpha*Q/2
        dM = (alpha*f(r0) + 2*Q*dQ/r0**2)*r0/2
        Htt_o = 2*dM/r0 - 2*Q*dQ/r0**2; dHtt_o = -2*dM/r0**2 + 4*Q*dQ/r0**3
        sides = {'+': dict(Htt=Htt_o, dHtt=dHtt_o, Htr=0, Hrr=Htt_o/f(r0)**2, K=0, dK=0, dat=dQ/r0**2, ar=0),
                 '-': dict(Htt=alpha*f(r0), dHtt=alpha*fp(r0), Htr=0, Hrr=0, K=0, dK=0, dat=-alpha*Q/(2*r0**2), ar=0)}
    return {s: Fr_from_components(M, Q, r0, qm, 1.0, 0, 0.0, c, 'even', ut, uph)*Y00 for s, c in sides.items()}

def low_l1odd(M, Q, r0, qm, model):
    """coefficient of D_10 on each side (l = 1, m = 0, gauge h_r = 0)."""
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    res = l1odd_mode(M, Q, r0, qm, model)
    out = {}
    for side, y in (('+', res['y_out']), ('-', res['y_in'])):
        comp = dict(ht=y[0], dht=y[1], hr=0.0, dao=y[3]) if model != 'B' else dict(ht=0, dht=0, hr=0, dao=y[3])
        out[side] = Fr_from_components(M, Q, r0, qm, 1.0, 0, 0.0, comp, 'odd', ut, uph)
    return out

def cfac(l, m):
    if l < 1 or abs(m) >= l: return 0.0
    return np.sqrt((l*l - m*m)/((2*l - 1)*(2*l + 1)))

def Fr_modes(M, Q, r0, qm, jmax=30, model='C', nproc=4):
    jobs = [(M, Q, r0, qm, l, m, model) for l in range(1, jmax + 2) for m in range(0, l + 1)
            if not (l == 1 and m == 0)]
    with Pool(nproc) as p:
        res = p.map(mode_task, jobs, chunksize=1)
    f0Y, f1D = {}, {}
    for l, m, par, out in res:
        for s in '+-':
            (f0Y if par == 'even' else f1D)[(l, m, s)] = out[s]
    o1 = low_l1odd(M, Q, r0, qm, model)
    for s in '+-':
        f1D[(1, 0, s)] = o1[s]
    l0 = low_l0(M, Q, r0, qm, model)
    Fj = {}
    for j in range(0, jmax + 1):
        Fj[j] = {}
        for s in '+-':
            tot = 0.0
            for m in range(0, j + 1):
                Yjm = complex(sph_harm_y(j, m, np.pi/2, 0.0))
                term = f0Y.get((j, m, s), 0.0)
                term += (j - 1)*cfac(j, m)*f1D.get((j - 1, m, s), 0.0)
                term -= (j + 2)*cfac(j + 1, m)*f1D.get((j + 1, m, s), 0.0)
                tot += (1.0 if m == 0 else 2.0)*np.real(Yjm*term)
            Fj[j][s] = tot
        if j == 0:
            for s in '+-':
                Fj[0][s] += np.real(l0[s])
    return Fj

def regularize_F(Fj, jmax):
    Fbar = {j: 0.5*(v['+'] + v['-']) for j, v in Fj.items()}
    zR, B, coef = P.regularize(Fbar, jmax, jmax - 14, 3)
    # diagnostic: allow a C/(j+1/2) term
    ls = np.arange(jmax - 14, jmax + 1)
    A = np.array([[1.0, 1/(l + 0.5)] + [P.basis(l, k) for k in (1, 2, 3)] for l in ls])
    c, *_ = np.linalg.lstsq(A, np.array([Fbar[l] for l in ls]), rcond=None)
    return dict(Fr=zR, B=B, Cdiag=c[1], Bdiag=c[0], spread=abs(P.regularize(Fbar, jmax, jmax - 10, 2)[0] - zR))

if __name__ == '__main__':
    M, Q, r0, qm = [float(x) for x in sys.argv[1:5]]
    model = sys.argv[5] if len(sys.argv) > 5 else 'C'
    Fj = Fr_modes(M, Q, r0, qm, 30, model)
    R = regularize_F(Fj, 30)
    print(f"{model} Q={Q} r0={r0} q/m={qm}: F^r = {R['Fr']:.12e}  B = {R['B']:.10e}  C/(j+1/2) diag {R['Cdiag']:.2e}  fit spread {R['spread']:.1e}")
    for j in (0, 1, 2, 5, 10, 20, 30):
        print(f"   j={j}: F+ = {Fj[j]['+']: .6e}  F- = {Fj[j]['-']: .6e}  (F+ - F-)/(2L) = {(Fj[j]['+'] - Fj[j]['-'])/(2*j + 1): .6e}")
