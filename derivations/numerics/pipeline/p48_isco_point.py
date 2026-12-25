"""Sec. 6: conservative O(e) self-force at one radius -> F0, F1, Fph1 and the SF part of w_r^2 (eq. isco-wr).
Usage: p48_isco_point.py M Q r0 qm [model] [jmax]; appends to isco_points.json."""
import sys, time, json, os, numpy as np
from p46_ecc_force import run, KEYS
from p47_ecc_low import low_contrib
from p45_isco_formula import coeffs
from ecc_core import ecc_orbit
import p28_redshift_total as P

def compute(M, Q, r0, qm, model='C', jmax=30):
    t0 = time.time()
    Fj = run(M, Q, r0, qm, model, jmax)
    l0 = low_contrib(M, Q, r0, qm, 'l0', model)
    for k in KEYS:
        for p in range(3):
            for s in '+-':
                Fj[k][p][0][s] += l0[s][k][p]
    from p46_ecc_force import cfac
    from p51_l1odd_ecc import contrib as l1odd_contrib
    l1 = l1odd_contrib(M, Q, r0, qm, model)
    from scipy.special import sph_harm_y
    for k in KEYS:
        for p in range(3):
            for s in '+-':
                # D_10 = (1) c(2,0) Y_20 ... re-expansion: j = 0 gets (j+2) c(j+1, 0) with minus sign, j = 2 gets (j-1) c(j, 0)
                for j, fac in ((0, -(0 + 2)*cfac(1, 0)), (2, (2 - 1)*cfac(2, 0))):
                    Fj[k][p][j][s] += fac*np.real(complex(sph_harm_y(j, 0, np.pi/2, 0.0)))*l1[s][k][p]
    reg = {}
    for k in KEYS:
        for p, name in enumerate(('0', 'c', 's')):
            Fbar = {j: 0.5*(v['+'] + v['-']) for j, v in Fj[k][p].items()}
            R, B, coef = P.regularize(Fbar, jmax, jmax - 14, 3)
            R2 = P.regularize(Fbar, jmax, jmax - 10, 2)[0]
            reg[k + name] = (R, abs(R - R2))
    o = ecc_orbit(M, Q, r0, qm); c = coeffs(M, Q, qm, r0)
    F0 = reg['Fr0'][0]; F1 = reg['Frc'][0]; Fph1 = reg['Fphs'][0]/o['wr']; Ft1 = reg['Fts'][0]/o['wr']
    orth = o['ut']*Ft1 + r0*F0/o['f0'] + o['uph']*Fph1
    S = c['alpha']*F0 + c['beta']*F1 + c['gamma']*Fph1
    return dict(M=M, Q=Q, r0=r0, qm=qm, model=model, jmax=jmax, F0=F0, F1=F1, Fph1=Fph1, Ft1=Ft1, orth=orth, S=S,
                wr2=c['wr2'], kappa=c['kappa'], Om=c['Om'], spreads={k: v[1] for k, v in reg.items()},
                diss={k: reg[k][0] for k in ('Frs', 'Ft0', 'Ftc', 'Fph0', 'Fphc')}, time=time.time() - t0)

if __name__ == '__main__':
    M, Q, r0, qm = [float(x) for x in sys.argv[1:5]]
    model = sys.argv[5] if len(sys.argv) > 5 else 'C'
    jmax = int(sys.argv[6]) if len(sys.argv) > 6 else 30
    R = compute(M, Q, r0, qm, model, jmax)
    print(f"{model} Q={Q} r0={r0} q/m={qm}: F0 = {R['F0']:.10e}  F1 = {R['F1']:.10e}  Fph1 = {R['Fph1']:.10e}  "
          f"S = {R['S']:.10e}  (w_r0^2 = {R['wr2']:.6e}), orthogonality {R['orth']:.1e}, {R['time']:.0f} s", flush=True)
    print('   spreads:', {k: f'{v:.1e}' for k, v in R['spreads'].items() if k in ('Fr0', 'Frc', 'Fphs')}, flush=True)
    fn = os.environ.get('ISCO_OUT', 'isco_points.json')   # far radii for figures go to a separate file
    data = json.load(open(fn)) if os.path.exists(fn) else []
    data.append(R); json.dump(data, open(fn, 'w'), indent=1)
