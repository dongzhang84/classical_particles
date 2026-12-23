"""Source modes of a charged point particle on a circular equatorial orbit in RN (Sec. 4.2).
Projections follow Burton & Osburn's definitions (their (A1)-(A9), complex conjugate harmonics):
  J^a = 4pi int j^a Ybar,  Jsharp = 4pi r^2/L int J^A Ybar_A,  Jflat = 4pi r^2/L int J^A Xbar_A,
  Q^ab = 8pi int T^ab Ybar,  Q^a = 16pi r^2/L int T^aB Ybar_B,  Qflat = 8pi r^2 int T^AB Omega_AB Ybar,
  Qsharp = 32pi r^4/((l+2)(l+1)l(l-1)) int T^AB Ybar_AB,  P^a = 16pi r^2/L int T^aB Xbar_B,
  P = 16pi r^4/((l+2)(l+1)l(l-1)) int T^AB Xbar_AB,
with T^ab = m u^a u^b delta3/(u^t r^2), j^a = q u^a delta3/(u^t r^2) on r = r0, theta = pi/2, phi = Omega t.
Each mode = (coefficient) * delta(r - r0) * exp(-i m Omega t); the coefficients are returned.
Harmonics at (pi/2, 0): Y, Y_phi = i m Y, X_phi = sin(th) d_th Y, Y_phph = (L/2 - m^2) Y,
X_phph = i m d_th Y (Martel-Poisson conventions; conjugates taken for the projections).
Checks: the five conservation laws with omega = m Omega (the radial one is the orbit's force balance);
comparison with Burton & Osburn's (A11)-(A19) as printed."""
import numpy as np, sympy as sp
from scipy.special import sph_harm_y

def orbit(M, Q, r0, qm):
    D = r0**2 - 3*M*r0 + 2*Q*Q
    ut = (-qm*Q*r0 + np.sqrt(qm**2*Q*Q*r0**2 + 4*r0**2*D))/(2*D)
    f0 = 1 - 2*M/r0 + Q*Q/r0**2
    uph = np.sqrt(f0*ut**2 - 1)/r0
    return ut, uph, uph/ut, f0

def harmonics(l, m):
    th, ph = sp.symbols('theta phi', real=True)
    Ys = sp.Ynm(l, m, th, ph).expand(func=True)
    vals = {}
    Y0 = complex(sp.N(Ys.subs({th: sp.pi/2, ph: 0}), 20))
    dth = complex(sp.N(sp.diff(Ys, th).subs({th: sp.pi/2, ph: 0}), 20))
    return Y0, dth

def source_modes(M, Q, r0, qm, l, m, mass=1.0):
    ut, uph, Om, f0 = orbit(M, Q, r0, qm)
    q = qm*mass
    L = l*(l + 1)
    Y, Yth = harmonics(l, m)
    Yb, Ythb = np.conj(Y), np.conj(Yth)
    Yph_b = -1j*m*Yb                       # conj of Y_phi = i m Y
    Xph_b = Ythb                           # conj of X_phi = sin(th) d_th Y at th = pi/2
    Yphph_b = (L/2 - m*m)*Yb
    Xphph_b = -1j*m*Ythb                   # conj of X_phph = i m d_th Y
    dens_m = mass/(ut*r0**2); dens_q = q/(ut*r0**2)   # coefficient of delta3 in T^ab/(u^a u^b), j^a/u^a
    lm4 = (l + 2)*(l + 1)*l*(l - 1)
    S = {}
    S['Jt'] = 4*np.pi*dens_q*ut*Yb
    S['Jsharp'] = 4*np.pi*r0**2/L*dens_q*uph*Yph_b
    S['Jflat'] = 4*np.pi*r0**2/L*dens_q*uph*Xph_b
    S['Qtt'] = 8*np.pi*dens_m*ut*ut*Yb
    S['Qt'] = 16*np.pi*r0**2/L*dens_m*ut*uph*Yph_b
    S['Qflat'] = 8*np.pi*r0**2*dens_m*uph*uph*1.0*Yb            # Omega_phph = sin^2 = 1
    S['Qsharp'] = 32*np.pi*r0**4/lm4*dens_m*uph*uph*Yphph_b if l >= 2 else 0.0
    S['Pt'] = 16*np.pi*r0**2/L*dens_m*ut*uph*Xph_b
    S['P'] = 16*np.pi*r0**4/lm4*dens_m*uph*uph*Xphph_b if l >= 2 else 0.0
    for k in ['Jr', 'Qtr', 'Qrr', 'Qr', 'Pr']:
        S[k] = 0.0
    return S, dict(ut=ut, uph=uph, Om=Om, f0=f0, Y=Y, Yth=Yth)

def conservation(M, Q, r0, qm, l, m):
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']; L = l*(l + 1); f0 = o['f0']; r = r0
    res = {}
    res['charge (2.36)'] = 1j*w*S['Jt'] + L/r**2*S['Jsharp']
    res['t (2.38)'] = 1j*w*S['Qtt'] + L/(2*r**2)*S['Qt']
    res['r (2.39), force balance'] = 2*Q*f0/r**2*S['Jt'] + f0*(Q*Q - M*r)/r**3*S['Qtt'] + f0/r*S['Qflat']
    res['angular even (2.40)'] = 1j*w*S['Qt'] - S['Qflat'] + (l + 2)*(l - 1)/(2*r**2)*S['Qsharp']
    res['angular odd (2.37)'] = 1j*w*S['Pt'] + (l + 2)*(l - 1)/r**2*S['P']
    scale = max(abs(v) for v in S.values() if not isinstance(v, float) or v != 0)
    return {k: abs(v)/scale for k, v in res.items()}

if __name__ == '__main__':
    print('conservation laws (relative residuals; should vanish):')
    for (Q, r0, qm, l, m) in [(0.6, 7.0, 1.5, 2, 2), (0.6, 7.0, -1.5, 3, 1), (0.9, 9.0, 0.8, 4, 3), (0.3, 6.0, 0.5, 5, 0)]:
        c = conservation(1.0, Q, r0, qm, l, m)
        print(f'  Q={Q} r0={r0} q/m={qm} l={l} m={m}: ' + ', '.join(f'{k} {v:.1e}' for k, v in c.items()))
    print('comparison with Burton-Osburn (A11)-(A19) as printed (ratio ours/BO):')
    for (Q, r0, qm, l, m) in [(0.6, 7.0, 1.5, 3, 1), (0.6, 7.0, 1.5, 3, 2)]:
        print(f'  l={l} m={m} ({"even" if (l + m) % 2 == 0 else "odd"} parity source):')
        S, o = source_modes(1.0, Q, r0, qm, l, m)
        ut, uph, Y, Yth = o['ut'], o['uph'], o['Y'], o['Yth']
        q = qm; L = l*(l + 1); lm4 = (l + 2)*(l + 1)*l*(l - 1)
        Yph = 1j*m*Y; Xph = Yth; Yphph = (L/2 - m*m)*Y; Xphph = 1j*m*Yth
        BO = {'Jt': 4*np.pi*q/r0**2*Y, 'Jsharp': 4*np.pi*q*uph/(L*ut)*Yph, 'Jflat': 4*np.pi*q*uph/(L*ut)*Xph,
              'Qtt': 8*np.pi*ut/r0**2*Y, 'Qt': 16*np.pi*uph/L*Yph, 'Qflat': 8*np.pi*uph**2/ut*Y,
              'Qsharp': 32*np.pi*r0**2*uph**2/(lm4*ut)*Yphph, 'Pt': 16*np.pi*uph/L*Xph, 'P': 16*np.pi*r0**2*uph**2/(lm4*ut)*Xphph}
        for k, v in BO.items():
            print(f'    {k:7s} ours/BO = {complex(S[k]/v):.6f}' if abs(v) > 1e-14 else f'    {k:7s} zero (parity)')
