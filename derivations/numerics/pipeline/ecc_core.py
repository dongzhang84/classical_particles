"""O(e) eccentric-orbit machinery (ISCO shift, Sec. 6).  Orbit (BS 2009 parametrization, background order):
  r_p = r0 (1 - e cos w_r tau),  E, L fixed,  u^t = (E - (q/m)Q/r)/f,  u^phi = L/r^2,  u^r = r0 e w_r sin w_r tau.
In coordinate time, varpi = w_r/u^t_0 and cos w_r tau = cos varpi t at O(e); phi_p = Omega t + e dphi_s sin varpi t.
Mode (l, m) of the field is a sum over n of C_n psi_hat_{w_n}(r) e^{-i w_n t}, w_n = m Omega + n varpi.  At O(e) only
n = 0 (amplitude unchanged) and n = +-1 enter.  For a delta-source located at r_s with coefficients X (the projected
source components, eq. circsrc generalized to u^r != 0) the outside amplitudes are K(r_s, X) = Mm(r_s)^{-1} jump;
the eccentric amplitudes are Fourier averages over t:
  C_{+-1} = 1/2 [dr_c d_rs K + K(dX_c)] + (+-i/2) [K(dX_s) - i m dphi_s K]      (all K at w_{+-1})
with dr_c = -r0 and dX_c, dX_s the cos and sin parts of the source coefficients (per unit e).
The one-sided field at the particle is evaluated from the extended homogeneous solutions."""
import numpy as np, sympy as sp, functools
from scipy.integrate import solve_ivp
from circ_modes import coefficients, CircMode
from p16_circ_sources import harmonics
r_ = sp.symbols('r', positive=True)
w_ = sp.symbols('w')
NAMES = ['Jt', 'Jr', 'Jsharp', 'Jflat', 'Qtt', 'Qtr', 'Qrr', 'Qt', 'Qr', 'Qflat', 'Qsharp', 'Pt', 'Pr', 'P']

def ecc_orbit(M, Q, r0, qm):
    """test-orbit data at r0 and the O(e) amplitudes (per unit e)."""
    D = r0**2 - 3*M*r0 + 2*Q*Q
    f = lambda r: 1 - 2*M/r + Q*Q/r**2
    fp = lambda r: 2*M/r**2 - 2*Q*Q/r**3
    ut = (-qm*Q*r0 + np.sqrt(qm**2*Q*Q*r0**2 + 4*r0**2*D))/(2*D)
    f0 = f(r0); uph = np.sqrt(f0*ut**2 - 1)/r0; Om = uph/ut
    E = f0*ut + qm*Q/r0; L = r0**2*uph
    # radial epicyclic frequency (proper time): w_r^2 = -d/dr Feff(r, E, L) at r0 (p45, test part)
    def Feff(r):
        u_t = (E - qm*Q/r)/f(r); u_p = L/r**2
        return -f(r)*fp(r)/2*u_t**2 + r*f(r)*u_p**2 + qm*f(r)*Q*u_t/r**2
    h = 1e-4*r0
    wr2 = -(-Feff(r0 + 2*h) + 8*Feff(r0 + h) - 8*Feff(r0 - h) + Feff(r0 - 2*h))/(12*h)
    wr = np.sqrt(wr2) if wr2 > 0 else np.nan
    varpi = wr/ut
    dut_dr = qm*Q/r0**2/f0 - (E - qm*Q/r0)*fp(r0)/f0**2
    dr_c = -r0
    dut_c = dut_dr*dr_c; duph_c = -2*L/r0**3*dr_c
    ur_s = r0*wr
    dOm_c = duph_c/ut - uph*dut_c/ut**2
    dphi_s = dOm_c/varpi
    return dict(ut=ut, uph=uph, Om=Om, f0=f0, E=E, L=L, wr=wr, wr2=wr2, varpi=varpi, dr_c=dr_c, dut_c=dut_c,
                duph_c=duph_c, ur_s=ur_s, dphi_s=dphi_s)

@functools.lru_cache(maxsize=None)
def _harm(l, m):
    return harmonics(l, m)

def src_general(M, Q, rs, qm, l, m, ut, ur, uph, mass=1.0):
    """projected source coefficients (of delta(r - rs) e^{-i m phi_p}) for a particle at rs with 4-velocity (ut, ur, uph)."""
    q = qm*mass; L = l*(l + 1)
    Y, Yth = _harm(l, m)
    Yb, Ythb = np.conj(Y), np.conj(Yth)
    Yph_b = -1j*m*Yb; Xph_b = Ythb; Yphph_b = (L/2 - m*m)*Yb; Xphph_b = -1j*m*Ythb
    dm = mass/(ut*rs**2); dq = q/(ut*rs**2)
    lm4 = (l + 2)*(l + 1)*l*(l - 1)
    S = {}
    S['Jt'] = 4*np.pi*dq*ut*Yb
    S['Jr'] = 4*np.pi*dq*ur*Yb
    S['Jsharp'] = 4*np.pi*rs**2/L*dq*uph*Yph_b
    S['Jflat'] = 4*np.pi*rs**2/L*dq*uph*Xph_b
    S['Qtt'] = 8*np.pi*dm*ut*ut*Yb
    S['Qtr'] = 8*np.pi*dm*ut*ur*Yb
    S['Qrr'] = 8*np.pi*dm*ur*ur*Yb
    S['Qt'] = 16*np.pi*rs**2/L*dm*ut*uph*Yph_b
    S['Qr'] = 16*np.pi*rs**2/L*dm*ur*uph*Yph_b
    S['Qflat'] = 8*np.pi*rs**2*dm*uph*uph*Yb
    S['Qsharp'] = 32*np.pi*rs**4/lm4*dm*uph*uph*Yphph_b if l >= 2 else 0.0
    S['Pt'] = 16*np.pi*rs**2/L*dm*ut*uph*Xph_b
    S['Pr'] = 16*np.pi*rs**2/L*dm*ur*uph*Xph_b
    S['P'] = 16*np.pi*rs**4/lm4*dm*uph*uph*Xphph_b if l >= 2 else 0.0
    return S

@functools.lru_cache(maxsize=None)
def _srcAB_funcs(M, Q, l, parity, model):
    """lambdified (a_k - b_k', b_k) per source name, functions of (r, w): A = sum (a - b') X, B = sum b X."""
    from circ_modes import source_AB
    import circ_modes
    Ms, Qs = sp.nsimplify(M), sp.nsimplify(Q)
    # rebuild the symbolic S, Z of source_AB with symbolic w by calling it on symbols
    X = {n: sp.Symbol('X_' + n) for n in NAMES}; Xp = {n: sp.Symbol('Xp_' + n) for n in NAMES}
    exprs = _master_sources(Ms, Qs, l, parity, model, X, Xp)
    out = []
    for E in exprs:
        fa, fb = {}, {}
        for n in NAMES:
            a_k = sp.diff(E, X[n]); b_k = sp.diff(E, Xp[n])
            A_k = a_k - sp.diff(b_k, r_)
            fa[n] = sp.lambdify((r_, w_), A_k, 'numpy'); fb[n] = sp.lambdify((r_, w_), b_k, 'numpy')
        out.append((fa, fb))
    return out

def _master_sources(M, Q, l, parity, model, X, Xp):
    """same expressions as circ_modes.source_AB (copied, w symbolic)."""
    lam = sp.Rational((l + 2)*(l - 1), 2)
    f = 1 - 2*M/r_ + Q**2/r_**2
    I = sp.I; w = w_
    if parity == 'even':
        P = r_*(3*M + lam*r_) - 2*Q**2
        S = (r_**2*f*X['Qr'] + r_**3*X['Qrr'] - f*P/r_*X['Qsharp'] - I*w*r_**4*f/(lam + 1)*X['Qtr'] + r_**4*f**3/(lam + 1)*Xp['Qtt']
             - f**2*r_*(r_**2*(12*M**2 + 3*(lam - 3)*M*r_ + (lam - 1)*lam*r_**2) + 2*Q**2*r_*(5*r_ - 8*M) + 4*Q**4)/((lam + 1)*P)*X['Qtt']
             + 2*Q*r_**2*f**2/(lam + 1)*X['Jt'])/P
        Z = (r_**2*Q/(2*P)*(I*w*r_*f/(lam + 1)*X['Qtr']
                            + f**2*(r_*(2*(lam + 3)*Q**2 + lam*(lam + 1)*r_**2) - M*(2*Q**2 + (lam + 3)*r_**2))/(r_*(lam + 1)*P)*X['Qtt']
                            - X['Qrr'] - f/r_*X['Qr'] - f**3*r_/(lam + 1)*Xp['Qtt'])
             + r_**2*f**2/(2*(lam + 1))*Xp['Jt'] - I*w*r_**2/(2*(lam + 1))*X['Jr']
             - f*(Q**4 + Q**2*r_*(3*r_ - 4*M) + r_**2*(M - r_)*(3*M + lam*r_))/(r_*(lam + 1)*P)*X['Jt'])
    else:
        n2 = (l + 2)*(l - 1)
        S = 4*f*(M*r_ - Q**2)/(r_**2*n2)*X['Pt'] - 2*I*w*r_/n2*X['Pr'] + 2*f**2*r_/n2*Xp['Pt']
        Z = -f*X['Jflat']
    if model == 'B':
        S = 0*r_
        if parity == 'even':
            Z = r_**2*f**2/(2*(lam + 1))*Xp['Jt'] - I*w*r_**2/(2*(lam + 1))*X['Jr'] + f*(r_ - M)/(lam + 1)*X['Jt']
        else:
            Z = -f*X['Jflat']
    return (S, Z)

def AB_fast(M, Q, l, parity, model, rs, w, src):
    A, B = [], []
    for fa, fb in _srcAB_funcs(float(M), float(Q), l, parity, model):
        a = sum(complex(fa[n](rs, w))*c for n, c in src.items() if not (isinstance(c, float) and c == 0.0))
        b = sum(complex(fb[n](rs, w))*c for n, c in src.items() if not (isinstance(c, float) and c == 0.0))
        A.append(a); B.append(b)
    return np.array(A, dtype=complex), np.array(B, dtype=complex)

class ExtMode(CircMode):
    """CircMode whose four homogeneous solutions are kept as dense output on [r0 - span, r0 + span]."""
    def __init__(self, M, Q, r0, l, m, w, model='C', span=None, **kw):
        self._span = span if span is not None else 0.02*r0
        self._model = model
        zero = {n: 0.0 for n in NAMES}
        super().__init__(M, Q, r0, l, m, w, zero, model=model, **kw)

    def _solve(self):
        w, r0, rp = self.w, self.r0, self.rp
        a, b = r0 - self._span, r0 + self._span
        opts = dict(method='DOP853', rtol=1e-12, atol=1e-14, dense_output=True)
        from circ_modes import X0, RFAC, RIFAC
        self.ins, self.outs = [], []
        for c in self.hser:
            x0 = X0
            phi = sum(c[k]*x0**k for k in range(len(c))); dphi = sum(k*c[k]*x0**(k - 1) for k in range(1, len(c)))
            rs = self.rstar(rp + x0); fr = self.fN(rp + x0)
            e = np.exp(-1j*self.sgn*w*rs)
            psi = e*phi; dpsi = e*(dphi - 1j*self.sgn*w/fr*phi)
            sol = solve_ivp(self.rhs, (rp + x0, b), [psi[0], dpsi[0], psi[1], dpsi[1]], **opts)
            self.ins.append(sol.sol)
        if w == 0:
            R = RFAC*max(r0, 10*self.M)
            for e in (np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)):
                y0 = [e[0], -self.l/R*e[0], e[1], -self.l/R*e[1]]
                sol = solve_ivp(self.rhs, (R, a), y0, **opts)
                self.outs.append(sol.sol)
        else:
            ri = max(RIFAC/abs(w) + 10*self.M, 4*r0)
            for d in self.iser:
                u = 1/ri
                phi = sum(d[k]*u**k for k in range(len(d))); dphi_du = sum(k*d[k]*u**(k - 1) for k in range(1, len(d)))
                dphi = -u*u*dphi_du
                e = np.exp(1j*self.sgn*w*self.rstar(ri)); fr = self.fN(ri)
                psi = e*phi; dpsi = e*(dphi + 1j*self.sgn*w/fr*phi)
                sol = solve_ivp(self.rhs, (ri, a), [psi[0], dpsi[0], psi[1], dpsi[1]], **opts)
                self.outs.append(sol.sol)

    def basis(self, r):
        return [s(r) for s in self.outs], [s(r) for s in self.ins]

    def K(self, rs, src):
        """outside amplitudes (C+ (2), C- (2)) for a delta-source at rs with coefficients src (frequency self.w)."""
        A, B = AB_fast(self.M, self.Q, self.l, self.parity, self._model, rs, self.w, src)
        f0 = 1 - 2*self.M/rs + self.Q**2/rs**2; f0p = 2*self.M/rs**2 - 2*self.Q**2/rs**3
        j0 = B/f0**2; j1 = (A + f0*f0p*j0)/f0**2
        jump = np.array([j0[0], j1[0], j0[1], j1[1]], dtype=complex)
        outs, ins = self.basis(rs)
        Mm = np.array([[outs[0][i], outs[1][i], -ins[0][i], -ins[1][i]] for i in range(4)])
        return np.linalg.solve(Mm, jump)

    def field(self, C, r):
        """(psi, psi') one-sided at r: + side from C[:2] with outgoing basis, - side from C[2:] with ingoing basis."""
        outs, ins = self.basis(r)
        return C[0]*outs[0] + C[1]*outs[1], C[2]*ins[0] + C[3]*ins[1]
