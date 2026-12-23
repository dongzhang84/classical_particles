"""Sec. 3.7.4: the static l = 0 and l = 1 modes solved from our own field equations (Sec. 2.1, checked against
Burton-Osburn), in the same gauge form as the l >= 2 modes near the particle: H0 = H2 = K = W
(h_tt = f W Y, h_rr = W Y / f, h_AB = r^2 W Omega_AB Y), electric potential a_t.
Step 1 (this part): reduce the field equations to ODEs for W and a_t, for l = 0 and l = 1, omega = 0."""
import sympy as sp
r, M, Q = sp.symbols('r M Q', positive=True)
W, at = sp.Function('W')(r), sp.Function('at')(r)
d = lambda e, n=1: sp.diff(e, r, n)
f = 1 - 2*M/r + Q**2/r**2
def eqs(L):
    Htt, Hrr, K, Htr, ar = f*W, W/f, W, 0, 0
    w = 0
    return {
     'Jt': d(at, 2) + 2/r*d(at) - L/(r**2*f)*at + Q/(2*r**2*f)*d(Htt) - f*Q/(2*r**2)*d(Hrr) + Q/r**2*d(K) + Q*(Q**2 - M*r)/(r**5*f**2)*(Htt + f**2*Hrr),
     'Qtt': -d(K, 2) - (2*Q**2 + r*(3*r - 5*M))/(f*r**3)*d(K) + f/r*d(Hrr) + (L - 2)/(2*f*r**2)*K
            - (4*Q**2 - r*(4*M + r*(L + 2)))/(2*r**4)*Hrr - Q**2/(r**4*f**2)*Htt - 2*Q/(r**2*f)*d(at),
     'Qrr': f*(r - M)/r**2*d(K) - f/r*d(Htt) - f*(L - 2)/(2*r**2)*K - f**2/r**2*Hrr - (2*Q**2 - r*(4*M + r*L))/(2*r**4)*Htt + 2*f*Q/r**2*d(at),
     'Qr': d(Htt) - f*d(K) - (r - M)/(r**2*f)*Htt + f*(r - M)/r**2*Hrr + 4*Q/r**2*at,
     'Qflat': f*d(K, 2) - d(Htt, 2) + 2*(r - M)/r**2*d(K) - (2/r - (r - M)/(r**2*f))*d(Htt) - f*(r - M)/r**2*d(Hrr)
              + L/(2*r**2*f)*(Htt - f**2*Hrr) + 2*(r - M)*(Q**2 - M*r)/(f**2*r**5)*(Htt + f**2*Hrr) - 4*Q/r**2*d(at),
     'Qsharp': Htt/f - f*Hrr,
    }
for L in (0, 2):
    print(f'l = {0 if L == 0 else 1}:')
    for k, e in eqs(L).items():
        print('  ', k, '=', sp.factor(sp.simplify(e)))


# ---------------- Step 2: solve the l = 0, 1 modes and use them in the mode sum ----------------
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp, quad
def low_modes(Mv, Qv, bv, m=1.0):
    """P_l-normalized (value at theta = 0) W_l and dPhi_l, l = 0, 1, from the reduced field equations.
    l = 0:  W'' + 2W'/r = -(2m/(b^2 sqrt f_b)) delta(r-b);  W = A + B/r (in), C/r (out); the free constant is
            fixed by the convention that the hole's flux mass is unchanged (computed below);
    l = 1:  W'' + 2W'/r - 2W/(r^2 f) = -(6m/(b^2 sqrt f_b)) delta(r-b);  regular at r+, decaying (r^-2) at infinity;
    both:   dPhi = (M r - Q^2) W/(2 Q r)."""
    M, Q, b = float(Mv), float(Qv), float(bv)
    f = lambda x: 1 - 2*M/x + Q*Q/x**2
    fb = f(b); rp = M + np.sqrt(M*M - Q*Q)
    # ---- l = 0: flux mass of the hole for W = A + B/r inside: linearize (1/4pi) oint (D_n N - (Phi/N) D_n Phi) dA
    rs, A_, B_ = sp.symbols('rs A_ B_')
    fs = 1 - 2*M/rs + Q**2/rs**2
    eps = sp.symbols('eps')
    Wf = A_ + B_/rs
    Phi = Q/rs + eps*(M*rs - Q**2)*Wf/(2*Q*rs)
    N = sp.sqrt(fs*(1 - eps*Wf))
    grr = (1 + eps*Wf)/fs
    dA = rs**2*(1 + eps*Wf)
    integrand = (sp.diff(N, rs)/sp.sqrt(grr) - Phi/N*sp.diff(Phi, rs)/sp.sqrt(grr))*dA
    dm = sp.simplify(sp.diff(integrand, eps).subs(eps, 0))
    print('   l=0: flux-mass change of the hole for W = A + B/r inside:', sp.factor(dm))
    sol = sp.solve(dm, B_)
    Bin_over_A = sol[0]/A_
    # continuity and jump: A + B/b = C/b, C - B = 2m/sqrt(fb)
    cQ0 = 2*m/np.sqrt(fb)
    Aval = sp.symbols('Aval')
    Bval = float(Bin_over_A)*Aval
    Cval = sp.solve(sp.Eq(Aval + Bval/b, (cQ0 + Bval)/b), Aval)
    A0 = float(Cval[0]); B0 = float(Bin_over_A)*A0; C0 = cQ0 + B0
    W0in = lambda x: A0 + B0/x; W0out = lambda x: C0/x
    dW0in = lambda x: -B0/x**2; dW0out = lambda x: -C0/x**2
    # ---- l = 1: homogeneous solutions, regular at r+ and decaying at infinity
    def rhs(x, y):
        return [y[1], -2*y[1]/x + 2*y[0]/(x*x*f(x))]
    x0 = (b - rp)*1e-4
    # regular branch near r+: W = x (1 + a x + ...); with f ~ f1 x: W'' = 2 W/(r+^2 f1 x) - 2W'/r  -> a = 1/(r+^2 f1) - 1/r+  (leading)
    f1 = 2*(M*rp - Q*Q)/rp**3
    a2 = (1/(rp*rp*f1) - 1/rp)/1.0/2*2/2
    # use a short Frobenius: W = x + c2 x^2, from x W'' ~ (2/(r+^2 f1)) W - (2x/r+) W'  ->  2 c2 = 2/(r+^2 f1) - 2/r+
    c2 = 1/(rp*rp*f1) - 1/rp
    yin = solve_ivp(rhs, (rp + x0, b), [x0 + c2*x0**2, 1 + 2*c2*x0], method='DOP853', rtol=1e-12, atol=1e-16, dense_output=True)
    R = 400*b
    yout = solve_ivp(rhs, (R, b), [R**-2, -2*R**-3], method='DOP853', rtol=1e-12, atol=1e-30, dense_output=True)
    cQ1 = 6*m/(b*b*np.sqrt(fb))
    # W = alpha * w_in (r<b), beta * w_out (r>b);  continuity, [W'] = -cQ1
    wi, dwi = yin.y[0, -1], yin.y[1, -1]; wo, dwo = yout.y[0, -1], yout.y[1, -1]
    Mm = np.array([[wi, -wo], [dwi, -dwo]]); rhs_ = np.array([0.0, cQ1])
    al, be = np.linalg.solve(Mm, rhs_)
    W1in = lambda x: al*yin.sol(x)[0]; W1out = lambda x: be*yout.sol(x)[0]
    dW1in = lambda x: al*yin.sol(x)[1]; dW1out = lambda x: be*yout.sol(x)[1]
    return dict(W0=(W0in, W0out), dW0=(dW0in, dW0out), W1=(W1in, W1out), dW1=(dW1in, dW1out), A0=A0, B0=B0, C0=C0)

if __name__ == '__main__':
    import sys
    sys.path.insert(0, '.')
    from p10_scan import cown
    from p7_route_a import regularize
    from static_parallel import run_point
    Mv, Qv, bv, m = 1, '0.6', 7, 1.0
    M, Q, b = 1.0, 0.6, 7.0
    f = lambda x: 1 - 2*M/x + Q*Q/x**2; fb = f(b)
    lm = low_modes(Mv, Qv, bv, m)
    K = m/(b*np.sqrt(fb))
    print(f'   l=0 inside: W = {lm["A0"]:.12f} + {lm["B0"]:.12f}/r   (BGR closed form: {2*K:.12f} + {-2*K*M:.12f}/r)')
    print(f'   l=0 outside: W = {lm["C0"]:.12f}/r   (BGR: {2*K*(b - M):.12f}/r)')
    # l = 1 against the BGR closed form (P_1 coefficient)
    Gs = np.sqrt(M*M - Q*Q); rpl, rmi = M + Gs, M - Gs
    def W1_bgr(x):
        pref = np.sqrt(3*np.pi)*m/Gs**3/np.sqrt(fb)*(b - rmi)/b*(x - rmi)/x*np.sqrt(3/(4*np.pi))
        if x < b:
            return pref*(2*Gs*(b - M) - (b - rpl)*(b - rmi)*np.log((b - rmi)/(b - rpl)))*(x - rpl)/(b - rmi)
        return pref*(2*Gs*(x - M) - (x - rpl)*(x - rmi)*np.log((x - rmi)/(x - rpl)))*(b - rpl)/(x - rmi)
    for x in (2.5, 5.0, 9.0, 20.0):
        ours = lm['W1'][0](x) if x < b else lm['W1'][1](x)
        print(f'   l=1 at r={x}: ours {ours:.12e}  BGR {W1_bgr(x):.12e}  rel {abs(ours/W1_bgr(x) - 1):.1e}')
    # charge of the hole from our l = 0 mode: dQ = Q W0 - r^2 dPhi0' (inside, any r)
    rr = 4.0
    W0, dW0 = lm['W0'][0](rr), lm['dW0'][0](rr)
    dPhi0p = (Q*Q/(2*Q*rr*rr))*W0 + (M*rr - Q*Q)/(2*Q*rr)*dW0
    dQBH = Q*W0 - rr**2*dPhi0p
    print(f'   hole charge change from our l=0 mode: {dQBH:.12e}   (analytic -q G2/(Mb-Q^2): {-(M*b - Q*Q)/(Q*b*np.sqrt(fb))*m*(M*M - Q*Q)/(M*b - Q*Q):.12e})')
