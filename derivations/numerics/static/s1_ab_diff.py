"""Step 1a-5: what is AB_lin - (BGR + alpha_Q dQ)?  Fit to homogeneous static modes:
dM (RN mass), dQ (RN charge), Tz (translation of the background along the axis, l = 1 gauge).
"""
import mpmath as mp
from s1_ab_fields import ab_HPhi, m1_of
mp.mp.dps = 40
for (M, Q, b) in [(1, mp.mpf('0.6'), 7), (1, mp.mpf('0.3'), 4), (2, mp.mpf('0.5'), 5)]:
    q = mp.mpf(1); G2 = M**2 - Q**2
    f = lambda r: 1 - 2*M/r + Q**2/r**2
    fb = f(b); m = q*Q*b*mp.sqrt(fb)/(M*b - Q**2); aQ = q*G2/(M*b - Q**2); ell = b - M
    rp = M + mp.sqrt(G2)
    def W(r, th):
        N = (r - M)*(b - M) - G2*mp.cos(th)
        D = mp.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*mp.cos(th) - G2*mp.sin(th)**2)
        return 2*m/(b*r*mp.sqrt(fb))*N/D
    P = lambda r, th: (M*r - Q**2)/(2*r*Q)*W(r, th)
    rows, rhs = [], []
    pts = [(rp + mp.mpf(x), mp.mpf(t)) for x in ['0.7', '3', '9', '25'] for t in ['0.3', '1.4', '2.8']]
    for (r, th) in pts:
        rho = mp.sqrt((r - M)**2 - G2)*mp.sin(th); z = ell - (r - M)*mp.cos(th)
        dH = mp.diff(lambda e: ab_HPhi(m1_of(e*q, M, Q, ell), e*q, M, Q, ell, rho, z)[0], 0)
        dP = mp.diff(lambda e: ab_HPhi(m1_of(e*q, M, Q, ell), e*q, M, Q, ell, rho, z)[1], 0)
        res = [dH - (-f(r)*W(r, th) + aQ*2*Q/r**2), dP - (P(r, th) + aQ/r)]
        # modes (H, Phi): dM: H=f -> -2/r ; dQ: H -> 2Q/r^2, Phi -> 1/r ;
        # Tz: shift of background by dz along +z_BGR: -dz * d/dz_BGR of (f, Q/r) ;
        # d/dz at fixed rho in RN Weyl: use numerical derivative through (r, th)(rho, z)
        def bg_at(rho_, zb):
            # invert Weyl -> (r, th): (r-M) = (P+ + P-)/2, P+- = sqrt(rho^2 + (zb +- G)^2)
            G = mp.sqrt(G2)
            x = (mp.sqrt(rho_**2 + (zb + G)**2) + mp.sqrt(rho_**2 + (zb - G)**2))/2
            rr = x + M
            return 1 - 2*M/rr + Q**2/rr**2, Q/rr
        zb = (r - M)*mp.cos(th)
        Tz = [-mp.diff(lambda s: bg_at(rho, zb + s)[k], 0) for k in (0, 1)]
        modes = [(-2/r, 0), (2*Q/r**2, 1/r), (Tz[0], Tz[1])]
        for k in (0, 1):
            rows.append([mo[k] for mo in modes]); rhs.append(res[k])
    A = mp.matrix(rows); y = mp.matrix(rhs)
    sol = mp.lu_solve(A.T*A, A.T*y)
    resid = mp.norm(A*sol - y)
    print(f'M={M} Q={Q} b={b}: coefficients dM={mp.nstr(sol[0], 15)}, dQ={mp.nstr(sol[1], 15)}, '
          f'Tz={mp.nstr(sol[2], 15)};  fit residual {mp.nstr(resid, 3)} (max |res| {mp.nstr(max(abs(v) for v in rhs), 3)})')
    print(f'     guesses: m N_b + qQ/b - m = {mp.nstr(m*mp.sqrt(fb) + q*Q/b - m, 12)}, aQ = {mp.nstr(aQ, 12)},'
          f' m = {mp.nstr(m, 12)}, q = {mp.nstr(q, 12)}')
