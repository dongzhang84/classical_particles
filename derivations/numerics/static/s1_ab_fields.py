"""Step 1a-4: direct field-level AB check with the roles swapped (big source = RN black hole,
small source = naked singularity).  AB exact scalars H = -g(xi,xi) and Phi (formulas as in
derivations/p1/code/ab_fields.py): small source 1 at Weyl z = 0, big source 2 at z = ell.
We take m2 = M, e2 = Q (big hole), e1 = eps q, and m1 from the AB balance condition at fixed
ell = b - M; d/d eps at eps = 0 of H and Phi at Weyl points must equal our first-order field:
    dH   = -f W + alpha_Q * 2Q/r^2 ,   dPhi = P + alpha_Q / r ,   alpha_Q = q G2/(M b - Q^2),
with W, P the BGR closed form, the point mapped by z_AB = ell - (r - M) cos th,
rho = sqrt((r-M)^2 - G2) sin th (Weyl coordinates are unperturbed at first order: H g_phph
is unchanged by W).  Also prints m1/eps against the particle's Killing energy m N_b + q Q/b.
"""
import mpmath as mp
mp.mp.dps = 40

def ab_HPhi(m1, e1, m2, e2, ell, rho, z):
    g = (m2*e1 - m1*e2)/(ell + m1 + m2)
    s1sq = m1**2 - e1**2 + 2*e1*g
    s2sq = m2**2 - e2**2 - 2*e2*g
    def bip(zk, sk2):
        w2 = rho**2 + (z - zk)**2
        x2 = (w2 + sk2 + mp.sqrt((w2 + sk2)**2 - 4*sk2*(z - zk)**2))/2
        x = mp.sqrt(x2)
        return x, (z - zk)/x
    x1, c1 = bip(0, s1sq)
    x2, c2 = bip(ell, s2sq)
    r1, r2 = x1 + m1, x2 + m2
    D = r1*r2 - (e1 - g - g*c2)*(e2 + g - g*c1)
    H = ((x1**2 - s1sq + g**2*(1 - c2**2))*(x2**2 - s2sq + g**2*(1 - c1**2)))/D**2
    Phi = ((e1 - g)*(r2 - m2) + (e2 + g)*(r1 - m1) + g*(m1*c1 + m2*c2))/D
    return H, Phi

def m1_of(e1, m2, e2, ell):
    # AB balance m1 m2 = (e1 - g)(e2 + g), g = (m2 e1 - m1 e2)/(ell + m1 + m2), solve for m1
    F = lambda m1: m1*m2 - (e1 - (m2*e1 - m1*e2)/(ell + m1 + m2))*(e2 + (m2*e1 - m1*e2)/(ell + m1 + m2))
    return mp.findroot(F, e1*e2*ell/(m2*(ell + m2) - e2**2))

if __name__ == '__main__':
    for (M, Q, b) in [(1, mp.mpf('0.6'), 7), (1, mp.mpf('0.3'), 4), (2, mp.mpf('0.5'), 5)]:
        q = mp.mpf(1)
        G2 = M**2 - Q**2
        f = lambda r: 1 - 2*M/r + Q**2/r**2
        fb = f(b)
        m = q*Q*b*mp.sqrt(fb)/(M*b - Q**2)
        aQ = q*G2/(M*b - Q**2)
        ell = b - M
        def W(r, th):
            N = (r - M)*(b - M) - G2*mp.cos(th)
            D = mp.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*mp.cos(th) - G2*mp.sin(th)**2)
            return 2*m/(b*r*mp.sqrt(fb))*N/D
        P = lambda r, th: (M*r - Q**2)/(2*r*Q)*W(r, th)
        dm1 = mp.diff(lambda e: m1_of(e*q, M, Q, ell), 0)
        print(f'M={M} Q={Q} b={b}: m1/eps = {mp.nstr(dm1, 15)},  m N_b + q Q/b = {mp.nstr(m*mp.sqrt(fb) + q*Q/b, 15)}')
        for (r, th) in [(mp.mpf(3), mp.mpf('0.4')), (b + 2, mp.mpf('2.5')), (mp.mpf(20), mp.mpf('1.2')),
                        (b - mp.mpf('0.5'), mp.mpf('0.05'))]:
            rho = mp.sqrt((r - M)**2 - G2)*mp.sin(th)
            z = ell - (r - M)*mp.cos(th)
            dH = mp.diff(lambda e: ab_HPhi(m1_of(e*q, M, Q, ell), e*q, M, Q, ell, rho, z)[0], 0)
            dP = mp.diff(lambda e: ab_HPhi(m1_of(e*q, M, Q, ell), e*q, M, Q, ell, rho, z)[1], 0)
            oH = -f(r)*W(r, th) + aQ*2*Q/r**2
            oP = P(r, th) + aQ/r
            print(f'   r={mp.nstr(r, 4):>5} th={mp.nstr(th, 3):>4}:  dH_AB={mp.nstr(dH, 14):>20} ours={mp.nstr(oH, 14):>20}'
                  f'   dPhi_AB={mp.nstr(dP, 14):>20} ours={mp.nstr(oP, 14):>20}')
