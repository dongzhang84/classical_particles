"""Sec. 4.5.4: comparison with Thompson-Wardell-Whiting 2019 (RW-gauge gravitational self-force, Schwarzschild).
Their RW force = sum over modes in RW gauge (l >= 2), asymptotically flat Zerilli monopole, odd Zerilli dipole, and an
even Zerilli dipole that vanishes outside the orbit, minus D^r_RW.  Our sum differs only by the even dipole (our l = 1,
m = +-1 from the master-function reconstruction) and by D^r_RW.  The TWW even dipole is minus the Detweiler-Poisson
exterior solution continued to r < r0 (a homogeneous gauge solution there):
  h_tt = 2 m E R f0/(r^2 f) (1 - r^3 Om^2/M) sin th cos(ph - Om t),  h_tr = -6 m E Om R f0/(r f^2) sin th sin(ph - Om t),
  h_rr = 6 m E R f0/(r^2 f^3) sin th cos(ph - Om t)   (E = f0 u^t, R = r0)."""
import sys, numpy as np, mpmath as mp
import warnings; warnings.filterwarnings('ignore')
from scipy.special import sph_harm_y
from p34_Fr_C import Fr_modes, regularize_F, mode_task
from circ_force import Fr_general
from p16_circ_sources import orbit

def D_RW_xi(M, r0):
    """D^r_RW from TWW's l = 0, 1 singular gauge vectors: D = -c (xi^{r,0} + xi^{r,1}), c = 3 M f0/(r0^2 (r0 - 3M))."""
    k = M/(r0 - 2*M); K = mp.ellipk(k); E = mp.ellipe(k); r0 = mp.mpf(r0)
    xi0 = -(r0 - 2*M)**0.5/(945*mp.pi*r0**2*(r0 - 3*M)**1.5)*((21824*M**3 - 56310*M**2*r0 + 32677*M*r0**2 - 4269*r0**3)*E
          + (r0 - 3*M)*(15488*M**2 - 14416*M*r0 + 2379*r0**2)*K)
    xi1 = (r0 - 2*M)**0.5/(10395*mp.pi*r0**2*(r0 - 3*M)**1.5)*((307520*M**3 - 566142*M**2*r0 + 311041*M*r0**2 - 47145*r0**3)*E
          + (r0 - 3*M)*(218240*M**2 - 174736*M*r0 + 67935*r0**2)*K)
    c = 3*M*(1 - 2*M/r0)/(r0**2*(r0 - 3*M))
    return float(-c*(xi0 + xi1))

def D_RW(M, r0):
    """D^r_RW as printed by TWW (their eq. for D_RW); it differs from D_RW_xi by ~1e-5 relative."""
    k = M/(r0 - 2*M); K = mp.ellipk(k); E = mp.ellipe(k)
    return float(-2*M*(r0 - 2*M)**1.5/(3465*mp.pi*r0**5*(r0 - 3*M)**2.5)
                 *((33728*M**3 + 26634*M**2*r0 - 24203*M*r0**2 - 93*r0**3)*E + (r0 - 3*M)*(23963*M**2 - 8080*M*r0 + 20883*r0**2)*K))

def tww_dipole_inside(M, r0):
    """F^r from the TWW even dipole at r -> r0^- (outside it vanishes)."""
    ut, uph, Om, f0 = orbit(M, 0.0, r0, 0.0)
    E = f0*ut; R = r0
    import sympy as sp
    r = sp.symbols('r', positive=True); f = 1 - 2*M/r
    Htt = -(2*E*R*f0/(r**2*f)*(1 - r**3*Om**2/M))      # minus the exterior form (amplitude of e^{i(ph - Om t)})
    Htr = -(-6*E*Om*R*f0/(r*f**2))*(-1j)               # sin -> Re[-i e^{i..}]
    Hrr = -(6*E*R*f0/(r**2*f**3))
    h = [[0j]*4 for _ in range(4)]; dh = [[0j]*4 for _ in range(4)]
    ev = lambda e: complex(sp.N(e.subs(r, r0)))
    h[0][0] = ev(Htt); dh[0][0] = ev(sp.diff(Htt, r))
    h[0][1] = h[1][0] = ev(Htr); h[1][1] = ev(Hrr)
    return np.real(Fr_general(M, 0.0, r0, 0.0, 1.0, 1, Om, h, dh, 0.0, 0.0, ut, uph))

if __name__ == '__main__':
    ref = {6.0: 8.6934324131015e-2, 10.0: 2.51925841277600e-2}
    for r0, tww in ref.items():
        M = 1.0
        Fj = Fr_modes(M, 0.0, r0, 0.0, 30, 'C')
        R = regularize_F(Fj, 30)
        l, m, par, out = mode_task((M, 0.0, r0, 0.0, 1, 1, 'C'))
        Y11 = complex(sph_harm_y(1, 1, np.pi/2, 0.0))
        ours_dip = np.mean([2*np.real(Y11*out[s]) for s in '+-'])
        tww_dip = 0.5*(tww_dipole_inside(M, r0) + 0.0)
        for name, D in (('printed D', D_RW(M, r0)), ('D from gauge vectors', D_RW_xi(M, r0))):
            Fconv = R['Fr'] - ours_dip + tww_dip - D
            print(f'r0={r0} [{name} = {D:.10e}]: converted {Fconv:.13e}  TWW table {tww:.13e}  rel diff {Fconv/tww - 1:.2e}', flush=True)
