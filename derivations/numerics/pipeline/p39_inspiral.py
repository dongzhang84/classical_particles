"""Ch. 5: adiabatic quasi-circular inspiral driven by the total energy flux (infinity + horizon).
  dr0/dt = -eps * Edot(r0) / (dE/dr0),   dphi/dt = Omega(r0),
E = f u^t + (q/m) Q/r0 (conserved energy per unit m, incl. electrostatic potential energy), Edot per (m/M)^2.
t and phi follow from one-dimensional integrals over r0 (no ODE):
  t(r) = (1/eps) int_r^{r_in} (dE/dr')/Edot(r') dr',   phi(r) = (1/eps) int_r^{r_in} Omega (dE/dr')/Edot dr'.
All inspiral times and phases scale as 1/eps at fixed q/m.  Flux grid: r0 in [r_ISCO + delta, r_max], denser near
the ISCO (r0 = r_isco + (r_max - r_isco) s^2, s uniform), cubic spline of ln Edot in ln(r0 - r_isco)."""
import json, os, sys, time, numpy as np
from multiprocessing import Pool
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from p20_flux_compare import isco, task as flux_task
from p16_circ_sources import orbit

def energy(M, Q, r0, qm):
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    return f0*ut + qm*Q/r0

def dEdr(M, Q, r0, qm, h=1e-5):
    return (-energy(M, Q, r0 + 2*h, qm) + 8*energy(M, Q, r0 + h, qm) - 8*energy(M, Q, r0 - h, qm)
            + energy(M, Q, r0 - 2*h, qm))/(12*h)

def flux_grid(pool, M, Q, qm, model, radii, lmax=14):
    jobs = [(M, Q, r0, qm, l, m, model) for r0 in radii for l in range(1, lmax + 1) for m in range(1, l + 1)]
    res = pool.map(flux_task, jobs, chunksize=4)
    out = {r0: 0.0 for r0 in radii}
    k = 0
    for r0 in radii:
        for l in range(1, lmax + 1):
            for m in range(1, l + 1):
                out[r0] += res[k][3] + res[k][4]; k += 1
    return np.array([out[r0] for r0 in radii])

class Inspiral:
    def __init__(self, M, Q, qm, radii, Edot):
        self.M, self.Q, self.qm = M, Q, qm
        self.ri = isco(M, Q, qm)
        x = np.log(np.array(radii) - self.ri)
        self.spl = CubicSpline(x, np.log(Edot))
        self.rmin, self.rmax = min(radii), max(radii)
    def Edot(self, r):
        return np.exp(self.spl(np.log(r - self.ri)))
    def dtdr(self, r):            # per eps = 1: dt/dr = -(dE/dr)/Edot  (dE/dr > 0 outside the ISCO)
        return dEdr(self.M, self.Q, r, self.qm)/self.Edot(r)
    def Omega(self, r):
        return orbit(self.M, self.Q, r, self.qm)[2]
    def t_phi(self, r_from, r_to):
        """time and orbital phase (eps = 1) to go from r_from down to r_to."""
        t = quad(self.dtdr, r_to, r_from, epsabs=0, epsrel=1e-11, limit=500)[0]
        ph = quad(lambda r: self.Omega(r)*self.dtdr(r), r_to, r_from, epsabs=0, epsrel=1e-11, limit=500)[0]
        return t, ph

if __name__ == '__main__':
    # Schwarzschild test: fluxes against Detweiler 2008 (Table, mu^-2 dE/dt), then the inspiral
    det = {6: 9.403393e-4, 8: 1.961045e-4, 10: 6.151631e-5, 12: 2.429170e-5, 14: 1.115762e-5,
           16: 5.708047e-6, 18: 3.166609e-6, 20: 1.871470e-6}
    M, Q, qm = 1.0, 0.0, 0.0
    t0 = time.time()
    with Pool(4) as pool:
        E_det = flux_grid(pool, M, Q, qm, 'C', [float(r) for r in det])
        for (r, ref), v in zip(det.items(), E_det):
            print(f'r0={r}: Edot = {v:.7e}  Detweiler {ref:.6e}  rel {v/ref - 1:+.1e}', flush=True)
        for N in (20, 40):
            s = np.linspace(0.02, 1.0, N)
            ri = isco(M, Q, qm); rmax = 40.0
            radii = list(ri + (rmax - ri)*s**2)
            Ed = flux_grid(pool, M, Q, qm, 'C', radii)
            json.dump(dict(radii=radii, Edot=list(Ed)), open(f'insp_grid_schw_N{N}.json', 'w'))
            ins = Inspiral(M, Q, qm, radii, Ed)
            for r_from in (10.0, 20.0, 30.0):
                t, ph = ins.t_phi(r_from, ri + 0.05)
                print(f'N={N}: from r0={r_from} to ISCO+0.05: t*eps = {t:.8e} M, orbital cycles*eps = {ph/(2*np.pi):.8e}', flush=True)
    print(f'time {time.time() - t0:.0f} s')
