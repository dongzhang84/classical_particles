"""Circular-orbit mode solver for the coupled master equations (Sec. 4.3), both parities, omega = m Omega.
  f (f psi')' + (omega^2 + V) psi = A delta(r-r0) + B delta'(r-r0),   psi = (h, a)  [h = h_even/odd, a = a_even/odd]
V: Burton-Osburn coefficients (even: checked in Sec. 2.2; odd: checked in Sec. 4.2).
Sources: our own projections (eq. circsrc, p16_circ_sources.py); odd EM master source = -f Jflat (Sec. 4.2).
Basis: outgoing at infinity psi ~ e^{+i w r*} e_k (asymptotic series in 1/r), ingoing at the horizon
psi ~ e^{-i w r*} e_k (power series in r - r+).  Jumps at r0: [psi] = B/f0^2, [psi'] = (A + f0 f0' [psi])/f0^2.
Energy flux (Burton-Osburn eq. 4.20 per (l, m>0); m<0 doubles it):
  dE/dt = w^2/(32 pi) [ (l+2)(l+1)l(l-1) (|C0+|^2 + |C0-|^2) + 16 l(l+1) (|C1+|^2 + |C1-|^2) ]."""
import numpy as np, sympy as sp, warnings
from scipy.integrate import solve_ivp
warnings.filterwarnings('ignore')
import os
RTOL = float(os.environ.get('CIRC_RTOL', '1e-12')); RFAC = float(os.environ.get('CIRC_RFAC', '50'))
X0 = float(os.environ.get('CIRC_X0', '1e-3')); RIFAC = float(os.environ.get('CIRC_RIFAC', '30'))
r_ = sp.symbols('r', positive=True)

def coefficients(M, Q, l, parity, model='C'):
    lam = sp.Rational((l + 2)*(l - 1), 2); L = l*(l + 1)
    f = 1 - 2*M/r_ + Q**2/r_**2
    if parity == 'even':
        P = r_*(3*M + lam*r_) - 2*Q**2
        al = 2*f*(Q**2*r_**2*(21*M**2 + 16*lam*M*r_ + 2*(lam - 1)*lam*r_**2)
                  - r_**3*(9*M**3 + 9*lam*M**2*r_ + 3*lam**2*M*r_**2 + lam**2*(lam + 1)*r_**3)
                  - 2*Q**4*r_*(8*M + 3*lam*r_) + 4*Q**6)/(r_**4*P**2)
        be = 8*f*Q*(-3*M**2*r_ + M*(Q**2 + 3*r_**2) + lam*(lam + 2)*r_**3)/(r_**2*P**2)
        si = -2*f*(-2*Q**2*r_**2*(9*M**2 + 8*lam*M*r_ + (lam - 1)*lam*r_**2) + 2*Q**4*r_*(8*M + 3*lam*r_)
                   + (lam + 1)*r_**4*(3*M + lam*r_)**2 - 4*Q**6)/(r_**4*P**2)
        ga = lam*f*Q*(-3*M**2*r_ + M*(Q**2 + 3*r_**2) + lam*(lam + 2)*r_**3)/(r_**2*P**2)
    else:
        al = -f*(L*r_**2 - 6*M*r_ + 4*Q**2)/r_**4; be = 8*f*Q/r_**3
        si = -f*(L*r_**2 + 4*Q**2)/r_**4; ga = f*Q*(l + 2)*(l - 1)/(2*r_**3)
    if model == 'B':
        # equation B: Maxwell on the fixed RN background, no metric perturbation (gravity row inert)
        VB = -f*l*(l + 1)/r_**2
        return f, sp.Matrix([[VB, 0], [0, VB]])
    return f, sp.Matrix([[al, be], [ga, si]])

def source_AB(M, Q, l, parity, w, r0, src, model='C'):
    """A, B (coefficients of delta, delta') of the master-equation sources, from the source modes
    src = {name: coefficient of delta(r-r0)} (eq. circsrc)."""
    lam = sp.Rational((l + 2)*(l - 1), 2); L = l*(l + 1)
    f = 1 - 2*M/r_ + Q**2/r_**2
    I = sp.I
    names = ['Jt', 'Jr', 'Jsharp', 'Jflat', 'Qtt', 'Qtr', 'Qrr', 'Qt', 'Qr', 'Qflat', 'Qsharp', 'Pt', 'Pr', 'P']
    X = {n: sp.Symbol('X_' + n) for n in names}; Xp = {n: sp.Symbol('Xp_' + n) for n in names}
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
        Z = -f*X['Jflat']                                        # sign: Sec. 4.2
    if model == 'B':
        S = 0*r_
        if parity == 'even':
            # verified in p18_em_fixed.py: f (f a')' + (w^2 - f L/r^2) a = Z_B
            Z = r_**2*f**2/(2*(lam + 1))*Xp['Jt'] - I*w*r_**2/(2*(lam + 1))*X['Jr'] + f*(r_ - M)/(lam + 1)*X['Jt']
        else:
            Z = -f*X['Jflat']
    A, B = [], []
    for E in (S, Z):
        a_val, b_val = 0, 0
        for n in names:
            a_k = sp.diff(E, X[n]); b_k = sp.diff(E, Xp[n])
            c = src.get(n, 0)
            if c == 0:
                continue
            a_val += complex(sp.N(a_k.subs(r_, r0))) * c - complex(sp.N(sp.diff(b_k, r_).subs(r_, r0))) * c
            b_val += complex(sp.N(b_k.subs(r_, r0))) * c
        A.append(a_val); B.append(b_val)
    return np.array(A, dtype=complex), np.array(B, dtype=complex)

class CircMode:
    def __init__(self, M, Q, r0, l, m, w, src, nser_h=10, nser_inf=14, model='C', adv=False):
        sgn = -1.0 if adv else 1.0      # adv: outgoing at the horizon, ingoing at infinity (advanced solution)
        self.sgn = sgn
        Ms, Qs = sp.nsimplify(M), sp.nsimplify(Q)
        self.M, self.Q, self.r0, self.l, self.m, self.w = float(M), float(Q), float(r0), l, m, w
        self.parity = 'even' if (l + m) % 2 == 0 else 'odd'
        f, V = coefficients(Ms, Qs, l, self.parity, model)
        self.fN = sp.lambdify(r_, f, 'numpy'); fpN = sp.lambdify(r_, sp.diff(f, r_), 'numpy')
        VN = sp.lambdify(r_, V, 'numpy')
        def rhs(r, y):
            fr = self.fN(r); fp = fpN(r); Vr = np.array(VN(r), dtype=complex)
            psi = np.array([y[0], y[2]]); dpsi = np.array([y[1], y[3]])
            d2 = ((-(w*w)*np.eye(2) - Vr) @ psi - fr*fp*dpsi)/fr**2
            return [y[1], d2[0], y[3], d2[1]]
        self.rhs = rhs
        A, B = source_AB(Ms, Qs, l, self.parity, w, r0, src, model)
        f0 = float(f.subs(r_, r0)); f0p = float(sp.diff(f, r_).subs(r_, r0))
        j0 = B/f0**2; j1 = (A + f0*f0p*j0)/f0**2
        self.jump = np.array([j0[0], j1[0], j0[1], j1[1]], dtype=complex)
        rp = float(Ms + sp.sqrt(Ms**2 - Qs**2)); rm = float(Ms - sp.sqrt(Ms**2 - Qs**2)); self.rp = rp
        self.rstar = lambda r: r + rp**2/(rp - rm)*np.log((r - rp)/float(Ms)) - (rm**2/(rp - rm)*np.log((r - rm)/float(Ms)) if rm > 0 else 0.0)
        # horizon series: (f phi')' - 2 i w phi' + U phi = 0, U = V/f
        import mpmath as mp
        U = V.applyfunc(lambda e: sp.cancel(e/f))
        with mp.workdps(40):
            rpm = mp.mpf(sp.N(Ms, 50)) + mp.sqrt(mp.mpf(sp.N(Ms, 50))**2 - mp.mpf(sp.N(Qs, 50))**2)
            fk = [complex(v) for v in mp.taylor(sp.lambdify(r_, f, 'mpmath'), rpm, nser_h + 1)]
            Ut = [[mp.taylor(sp.lambdify(r_, U[i, j], 'mpmath'), rpm, nser_h) for j in range(2)] for i in range(2)]
        Uk = [np.array([[complex(Ut[i][j][k]) for j in range(2)] for i in range(2)]) for k in range(nser_h + 1)]
        self.hser = []
        for c0 in (np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)):
            c = [c0]
            for n in range(1, nser_h + 1):
                acc = np.zeros(2, dtype=complex)
                for k in range(2, n + 1):
                    acc += n*fk[k]*(n - k + 1)*c[n - k + 1]
                for k in range(0, n):
                    acc += Uk[k] @ c[n - 1 - k]
                c.append(-acc/(n*n*fk[1] - 2j*sgn*w*n))
            self.hser.append(c)
        # infinity series: phi = sum d_n u^n, u = 1/r; f (f phi')' + 2 i w f phi' + V phi = 0 (derivatives in r)
        u = sp.symbols('u', positive=True)
        fu = f.subs(r_, 1/u); Vu = V.subs(r_, 1/u)
        N = nser_inf
        fser = sp.series(fu, u, 0, N + 3).removeO()
        Vser = Vu.applyfunc(lambda e: sp.series(e, u, 0, N + 3).removeO())
        fc = [complex(sp.N(fser.coeff(u, k))) for k in range(N + 3)]
        Vc = [np.array(Vser.applyfunc(lambda e: e.coeff(u, k)).evalf(), dtype=complex) for k in range(N + 3)]
        # operators on u^n:  d/dr = -u^2 d/du.  f phi' with phi = u^n: -n f u^{n+1};  f (f phi')' = f * (-u^2 d/du)(-n f u^{n+1})
        def poly_mul(a, b, K):
            out = [0j]*K
            for i, ai in enumerate(a):
                if ai == 0: continue
                for j, bj in enumerate(b):
                    if i + j < K: out[i + j] += ai*bj
            return out
        K = N + 3
        def op_coeffs(n):
            # returns list over powers of u of the scalar operator part acting on u^n (without V), and the V matrices
            fp_ = [0j]*K                                    # -n f u^{n+1}
            for k in range(K):
                if k + n + 1 < K: fp_[k + n + 1] += -n*fc[k]
            dfp = [0j]*K                                    # (-u^2 d/du) of fp_
            for p in range(K):
                if fp_[p] != 0 and p + 1 < K: dfp[p + 1] += -p*fp_[p]
            t1 = poly_mul(fc, dfp, K)                       # f (f phi')'
            t2 = [2j*sgn*w*v for v in fp_]                  # 2 i w f phi' (sign flipped for adv)
            return [t1[p] + t2[p] for p in range(K)]
        self.iser = []
        for d0 in ((np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)) if w != 0 else ()):
            d = [d0]
            ops = [op_coeffs(n) for n in range(N + 1)]
            for n in range(1, N + 1):
                # coefficient of u^{n+1}: sum_j ops[j][n+1] d_j + sum_j sum_k Vc[k] d_j [j + k = n+1] = 0
                acc = np.zeros(2, dtype=complex)
                for j in range(n):
                    acc += ops[j][n + 1]*d[j]
                for j in range(n):
                    k = n + 1 - j
                    if k < K: acc += Vc[k] @ d[j]
                coef = ops[n][n + 1]*np.eye(2) + Vc[1]
                d.append(np.linalg.solve(coef, -acc))
            self.iser.append(d)
        self._solve()

    def _solve(self):
        w, r0, rp = self.w, self.r0, self.rp
        opts = dict(method='DOP853', rtol=RTOL, atol=1e-14, dense_output=False)
        x0 = X0
        ins = []
        for c in self.hser:
            phi = sum(c[k]*x0**k for k in range(len(c))); dphi = sum(k*c[k]*x0**(k - 1) for k in range(1, len(c)))
            rs = self.rstar(rp + x0); fr = self.fN(rp + x0)
            e = np.exp(-1j*self.sgn*w*rs)
            psi = e*phi; dpsi = e*(dphi - 1j*self.sgn*w/fr*phi)
            sol = solve_ivp(self.rhs, (rp + x0, r0), [psi[0], dpsi[0], psi[1], dpsi[1]], **opts)
            ins.append(sol.y[:, -1])
        outs = []
        if w == 0:
            # static (m = 0) modes: decaying solutions ~ r^-l e_k started at R = 50 r0 and integrated inward
            # (inward integration suppresses the growing r^(l+1) admixture by (r0/R)^(2l+1))
            R = RFAC*max(r0, 10*self.M)
            for e in (np.array([1, 0], dtype=complex), np.array([0, 1], dtype=complex)):
                y0 = [e[0], -self.l/R*e[0], e[1], -self.l/R*e[1]]
                sol = solve_ivp(self.rhs, (R, r0), y0, **opts)
                outs.append(sol.y[:, -1])
        ri = (RIFAC/abs(w) if w != 0 else 0) + 10*self.M
        ri = max(ri, 4*r0)
        for d in self.iser:
            u = 1/ri
            phi = sum(d[k]*u**k for k in range(len(d))); dphi_du = sum(k*d[k]*u**(k - 1) for k in range(1, len(d)))
            dphi = -u*u*dphi_du
            e = np.exp(1j*self.sgn*w*self.rstar(ri)); fr = self.fN(ri)
            psi = e*phi; dpsi = e*(dphi + 1j*self.sgn*w/fr*phi)
            sol = solve_ivp(self.rhs, (ri, r0), [psi[0], dpsi[0], psi[1], dpsi[1]], **opts)
            outs.append(sol.y[:, -1])
        Mm = np.array([[outs[0][i], outs[1][i], -ins[0][i], -ins[1][i]] for i in range(4)])
        C = np.linalg.solve(Mm, self.jump)
        self.Cplus, self.Cminus = C[:2], C[2:]
        # (psi, psi') at r0 on each side: order (h, h', a, a')
        self.y_out = C[0]*outs[0] + C[1]*outs[1]
        self.y_in = C[2]*ins[0] + C[3]*ins[1]

    def flux(self):
        l, w = self.l, self.w
        lam4 = (l + 2)*(l + 1)*l*(l - 1)
        Einf = w*w/(32*np.pi)*(lam4*abs(self.Cplus[0])**2 + 16*l*(l + 1)*abs(self.Cplus[1])**2)
        Ehor = w*w/(32*np.pi)*(lam4*abs(self.Cminus[0])**2 + 16*l*(l + 1)*abs(self.Cminus[1])**2)
        return Einf, Ehor
