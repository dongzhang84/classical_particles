"""Step 1a-2: global (l = 0) content of the BGR solution, and of the two homogeneous RN modes.

For a closed surface r = r0 we compute, to first order in eps,
  charge   Qenc(r0) = (1/4pi) oint sqrt(-g) F^{tr} dth dph
  flux mass m(r0)   = (1/4pi) oint (D_n N - (Phi/N) D_n Phi) dA ,  N = sqrt(H) = sqrt(-g_tt).
In static electrovacuum both are independent of the surface between sources (checked below
at several r0), so for r+ < r0 < b they are the big black hole's own charge and mass, and for
r0 > b the totals.  The flux mass is the conserved electrostatic generalization of the Komar
mass: D.(D N - (Phi/N) D Phi) = 0 by the tt Einstein and the Maxwell equations.
Also: horizon area A = r+^2 oint (1 + W(r+,th)) dOmega.
Modes: BGR (W, P as in s1_bgr_check.py); dM: RN(M+dM, Q); dQ: RN(M, Q+dQ).
"""
import mpmath as mp
mp.mp.dps = 30

def make(M, Q, b, m=1):
    G2 = M**2 - Q**2
    f = lambda r: 1 - 2*M/r + Q**2/r**2
    fb = f(b)
    q = (M*b - Q**2)/(Q*b*mp.sqrt(fb))*m                    # Bonnor
    def W(r, th):
        N = (r - M)*(b - M) - G2*mp.cos(th)
        D = mp.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*mp.cos(th) - G2*mp.sin(th)**2)
        return 2*m/(b*r*mp.sqrt(fb))*N/D
    def P(r, th):
        return (M*r - Q**2)/(2*r*Q)*W(r, th)
    return f, q, W, P

def surface_ints(M, Q, b, r0, mode, m=1):
    """first-order charge and flux mass through r = r0 for a given mode.
    mode returns (g_tt, g_rr, g_thth, Phi) as functions of (r, th, e)."""
    def integrand_Q(th, e):
        gtt, grr, gthth, Phi = mode(e)
        # sqrt(-g) F^{tr} = sqrt(-g) g^tt g^rr F_tr,  F_tr = -d_r A_t = d_r Phi  (A_t = -Phi)
        dPhi = mp.diff(lambda rr: Phi(rr, th), r0)
        sg = mp.sqrt(-gtt(r0, th)*grr(r0, th))*gthth(r0, th)*mp.sin(th)
        return sg/(gtt(r0, th)*grr(r0, th))*dPhi * (-1)
    def integrand_m(th, e):
        gtt, grr, gthth, Phi = mode(e)
        N = lambda rr: mp.sqrt(-gtt(rr, th))
        Dn = lambda F: mp.diff(lambda rr: F(rr), r0)/mp.sqrt(grr(r0, th))
        dA = gthth(r0, th)*mp.sin(th)
        return (Dn(N) - Phi(r0, th)/N(r0)*Dn(lambda rr: Phi(rr, th)))*dA
    out = []
    for integ in (integrand_Q, integrand_m):
        val = lambda e: mp.quad(lambda th: integ(th, e), [0, mp.pi])/2       # (1/4pi) * 2pi
        out.append(mp.diff(val, 0))                                          # d/d eps at 0
    return out

def bgr_mode(M, Q, b):
    f, q, W, P = make(M, Q, b)
    def mode(e):
        return (lambda r, th: -(1 - e*W(r, th))*f(r), lambda r, th: (1 + e*W(r, th))/f(r),
                lambda r, th: r**2*(1 + e*W(r, th)), lambda r, th: Q/r + e*P(r, th))
    return mode

def rn_mode(M, Q, which):
    def mode(e):
        MM, QQ = (M + e, Q) if which == 'M' else (M, Q + e)
        ff = lambda r: 1 - 2*MM/r + QQ**2/r**2
        return (lambda r, th: -ff(r), lambda r, th: 1/ff(r), lambda r, th: r**2, lambda r, th: QQ/r)
    return mode

if __name__ == '__main__':
    for (M, Q, b) in [(1, mp.mpf('0.6'), 7), (1, mp.mpf('0.3'), 4), (1, mp.mpf('0.9'), 12)]:
        rp = M + mp.sqrt(M**2 - Q**2)
        f, q, W, P = make(M, Q, b)
        print(f'M={M} Q={Q} b={b}  (m=1, q={mp.nstr(q, 10)}, r+={mp.nstr(rp, 8)})')
        for r0 in [rp + (b - rp)/3, rp + 2*(b - rp)/3, 2*b, 5*b]:
            dQ, dm = surface_ints(M, Q, b, r0, bgr_mode(M, Q, b))
            print(f'  BGR  r0={mp.nstr(r0, 6):>8}:  dQ_enc = {mp.nstr(dQ, 15):>20}   dm_flux = {mp.nstr(dm, 15)}')
        for which in 'MQ':
            r0 = rp + (b - rp)/2
            dQ, dm = surface_ints(M, Q, b, r0, rn_mode(M, Q, which))
            print(f'  RN d{which}: dQ_enc = {mp.nstr(dQ, 12)}, dm_flux = {mp.nstr(dm, 12)}')
        WH = W(rp, mp.mpf('0.3'))
        print(f'  W on horizon at th=0.3: {mp.nstr(WH, 15)};  closed form 2m Gamma/(b r+ sqrt f_b) = '
              f'{mp.nstr(2*mp.sqrt(M**2-Q**2)/(b*rp*mp.sqrt(f(b))), 15)}')
        print(f'  E_int (BGR 305) = {mp.nstr(-(1 - (1 - M/b)/mp.sqrt(f(b))), 15)};  N_b*m + q*Q/b - m = '
              f'{mp.nstr(mp.sqrt(f(b)) + q*Q/b - 1, 15)}')
