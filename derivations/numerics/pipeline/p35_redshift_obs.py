"""Sec. 4.5-4.6: the observable.  O(m) change of the redshift u^t = dt/dtau at fixed orbital frequency Omega, for
equations C and B:  du^t = du^t_bg(F^r) + 1/2 u^t h^R_uu  (circ_force.dut_from), with
F^r from the mode sum over one-sided RW fields (p34) and 1/2 h^R_uu from p26 (only_h).  Low modes as in p27, p34.
Gauge invariance of the combination was checked mode by mode (Sec. 4.5)."""
import sys, json, os, time, numpy as np
from p26_redshift import run as run_z
from p27_low_modes import l0_mode, l1odd_mode
from p34_Fr_C import Fr_modes, regularize_F
from p16_circ_sources import orbit
from circ_force import dut_from
import p28_redshift_total as P

def half_huu(M, Q, r0, qm, lmax=30):
    zl2 = run_z(M, Q, r0, qm, lmax, 'C', 4, only_h=True)
    zl = {l: 0.5*(v[0] + v[1]) for l, v in zl2.items()}
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    zl[0] = 0.5*ut*ut*l0_mode(M, Q, r0, qm)['Htt']/np.sqrt(4*np.pi)
    o = l1odd_mode(M, Q, r0, qm)
    Yth = -np.sqrt(3/(4*np.pi))
    zl[1] = zl.get(1, 0.0) + 0.5*ut*ut*2*Om*0.5*(o['y_out'][0] + o['y_in'][0])*Yth
    zR, B, c = P.regularize(zl, lmax, lmax - 14, 3)
    return zR, abs(P.regularize(zl, lmax, lmax - 10, 2)[0] - zR)

def observable(M, Q, r0, qm, model):
    Fj = Fr_modes(M, Q, r0, qm, 30, model)
    R = regularize_F(Fj, 30)
    hh, hspread = (half_huu(M, Q, r0, qm) if model == 'C' else (0.0, 0.0))
    dut, dr = dut_from(M, Q, r0, qm, R['Fr'], 2*hh)
    return dict(Fr=R['Fr'], Cdiag=R['Cdiag'], Fspread=R['spread'], half_huu=hh, hspread=hspread, dut=dut, dr=dr)

if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for (Q, r0, qm) in [(0.0, 10.0, 0.0), (0.0, 10.0, 0.1), (0.6, 8.0, 0.5)]:
            for model in ('C', 'B'):
                o = observable(1.0, Q, r0, qm, model)
                print(f"{model} Q={Q} r0={r0} q/m={qm}: F^r={o['Fr']:.10e} (C-diag {o['Cdiag']:.1e}) 1/2 h_uu={o['half_huu']:.10e} "
                      f"du^t={o['dut']:.10e} dr={o['dr']:.4e}", flush=True)
