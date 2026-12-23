"""Double-precision version of p4_static_modes.py (same method: horizon Frobenius series + outward
integration, r^-l start at R and inward integration, jump conditions at r = b, reconstruction),
using scipy's DOP853 integrator.  Used for figures and quick scans; the 30-digit mpmath version
p4_static_modes.py is used for the precision checks."""
import numpy as np, sympy as sp, time
from scipy.integrate import solve_ivp, quad
from p4_static_modes import setup, r, h0, h1, a0, a1

class StaticMode:
    def __init__(self, Mv, Qv, bv, lv, m=1.0, Rfac=200, nser=8, rtol=1e-13):
        M, Q, b = sp.nsimplify(Mv), sp.nsimplify(Qv), sp.nsimplify(bv)
        self.M, self.Q, self.b, self.l, self.m = float(M), float(Q), float(b), lv, m
        S = setup(M, Q, lv)
        f = S['f']; fb = f.subs(r, b)
        lam, P = S['lam'], S['P']
        Nl = sp.sqrt(sp.Rational(2*lv + 1)/(4*sp.pi))
        mm = sp.nsimplify(m)
        q = (M*b - Q**2)/(Q*b*sp.sqrt(fb))*mm
        cQ = 8*sp.pi*mm*Nl/(b**2*sp.sqrt(fb)); cJ = 4*sp.pi*q*Nl/b**2
        g1 = -f**2*r*(r**2*(12*M**2 + 3*(lam - 3)*M*r + (lam - 1)*lam*r**2) + 2*Q**2*r*(5*r - 8*M) + 4*Q**4)/((lam + 1)*P)/P
        g2 = r**4*f**3/(lam + 1)/P
        g3 = 2*Q*r**2*f**2/(lam + 1)/P
        k1 = r**2*Q/(2*P)*f**2*(r*(2*(lam + 3)*Q**2 + lam*(lam + 1)*r**2) - M*(2*Q**2 + (lam + 3)*r**2))/(r*(lam + 1)*P)
        k2 = -r**2*Q/(2*P)*f**3*r/(lam + 1)
        k3 = -f*(Q**4 + Q**2*r*(3*r - 4*M) + r**2*(M - r)*(3*M + lam*r))/(r*(lam + 1)*P)
        k4 = r**2*f**2/(2*(lam + 1))
        A = [(g1*cQ + g3*cJ).subs(r, b) - (sp.diff(g2, r)*cQ).subs(r, b),
             (k1*cQ + k3*cJ).subs(r, b) - (sp.diff(k2, r)*cQ + sp.diff(k4, r)*cJ).subs(r, b)]
        B = [(g2*cQ).subs(r, b), (k2*cQ + k4*cJ).subs(r, b)]
        fpb = S['fp'].subs(r, b)
        j0 = [x/fb**2 for x in B]
        j1 = [(A[i] + fb*fpb*j0[i])/fb**2 for i in range(2)]
        self.jump = np.array([float(j0[0]), float(j1[0]), float(j0[1]), float(j1[1])])
        args = (r, h0, h1, a0, a1)
        # numerical callables
        al, be, ga, si = S['al'], S['be'], S['ga'], S['si']
        fp = S['fp']
        h2 = (-al*h0 - be*a0 - f*fp*h1)/f**2
        a2 = (-ga*h0 - si*a0 - f*fp*a1)/f**2
        self._rhs = sp.lambdify(args, [h1, h2, a1, a2], 'numpy')
        # fields: rebuild with numpy (re-lambdify the sympy field expressions stored in setup)
        self._fields = S['fields_sym'] if 'fields_sym' in S else None
        # horizon series (coefficients from mpmath.taylor, then float)
        from p4_static_modes import horizon_solutions
        rpm, sers = horizon_solutions(M, Q, S, nser)
        self.rp = float(rpm)
        self.ser = [[np.array([float(c[k][0]), float(c[k][1])]) for k in range(len(c))] for c in sers]
        self.Rfac, self.rtol = Rfac, rtol
        self.S = S
        self._solve()

    def rhs(self, t, y):
        return np.array(self._rhs(t, *y), dtype=float)

    def _solve(self):
        b, rp = self.b, self.rp
        x0 = (b - rp)*0.002
        ins = []
        for c in self.ser:
            val = sum(c[k]*x0**k for k in range(len(c)))
            der = sum(k*c[k]*x0**(k - 1) for k in range(1, len(c)))
            y0 = [val[0], der[0], val[1], der[1]]
            ins.append(solve_ivp(self.rhs, (rp + x0, b), y0, method='DOP853', rtol=self.rtol, atol=1e-300, dense_output=True))
        R = b*self.Rfac
        outs = []
        for comp in (0, 1):
            y0 = [0.0]*4
            y0[2*comp] = R**(-self.l); y0[2*comp + 1] = -self.l*R**(-self.l - 1)
            outs.append(solve_ivp(self.rhs, (R, b), y0, method='DOP853', rtol=self.rtol, atol=1e-300, dense_output=True))
        Yin = np.array([[ins[j].y[i, -1] for j in range(2)] for i in range(4)])
        Yout = np.array([[outs[j].y[i, -1] for j in range(2)] for i in range(4)])
        Mm = np.hstack([Yout, -Yin])
        self.c = np.linalg.solve(Mm, self.jump)
        self.ins, self.outs = ins, outs
        self.R = R

    def psi(self, rv, side=None):
        # side = +1 / -1 selects the outer / inner solution explicitly (used at rv = b itself)
        if (side == 1) or (side is None and rv > self.b):
            return sum(self.c[j]*self.outs[j].sol(rv) for j in range(2))
        return sum(self.c[2 + j]*self.ins[j].sol(rv) for j in range(2))

    def fields(self, rv, side=None):
        if not hasattr(self, '_fnum'):
            # numpy versions of the reconstruction formulas (the mpmath ones in setup are slow)
            self._fnum = {k: sp.lambdify(self.S['args'], v, 'numpy') for k, v in self.S['fields_sym'].items()}
        y = self.psi(rv, side)
        return {k: float(fn(rv, *[float(v) for v in y])) for k, fn in self._fnum.items()}

    def dfields(self, rv, side=None):
        if not hasattr(self, '_dnum'):
            self._dnum = {k: sp.lambdify(self.S['args'], v, 'numpy') for k, v in self.S['dfields_sym'].items()}
        y = self.psi(rv, side)
        return {k: float(fn(rv, *[float(v) for v in y])) for k, fn in self._dnum.items()}

    def reference(self, rv):
        M, Q, b, m, lv = self.M, self.Q, self.b, self.m, self.l
        G2 = M**2 - Q**2; fb = 1 - 2*M/b + Q**2/b**2
        def W(x):
            N_ = (rv - M)*(b - M) - G2*x
            D_ = np.sqrt((rv - M)**2 + (b - M)**2 - 2*(rv - M)*(b - M)*x - G2*(1 - x**2))
            return 2*m/(b*rv*np.sqrt(fb))*N_/D_
        from scipy.special import eval_legendre
        Wl = (2*lv + 1)/2*quad(lambda x: W(x)*eval_legendre(lv, x), -1, 1, points=[0.9, 0.99, 0.999], limit=400, epsabs=0, epsrel=1e-13)[0]
        Pl = (M*rv - Q**2)/(2*rv*Q)*Wl
        Nl = np.sqrt((2*lv + 1)/(4*np.pi)); fr = 1 - 2*M/rv + Q**2/rv**2
        return {'K': Wl/Nl, 'Htt': fr*Wl/Nl, 'at': -Pl/Nl}

if __name__ == '__main__':
    for (Mv, Qv, bv, lv) in [(1, '0.6', 7, 2), (1, '0.9', 4, 2)]:
        t0 = time.time()
        sm = StaticMode(Mv, Qv, bv, lv)
        t1 = time.time()
        for rv in [2.0 if Qv == '0.6' else 1.8, 5.5 if Qv == '0.6' else 3.2, 9.0, 15.0]:
            g, rf = sm.fields(rv), sm.reference(rv)
            print(f'  Q={Qv} b={bv} l={lv} r={rv}: ' + '  '.join(f'{k} rel {abs(g[k]/rf[k]-1):.1e}' for k in g), flush=True)
        print(f'  setup+solve {t1 - t0:.1f}s, checks {time.time() - t1:.1f}s', flush=True)
