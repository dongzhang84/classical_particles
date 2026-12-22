"""Step 1a-5: field-level AB check done at fixed Weyl coordinates of the first-order metric.

Weyl rho^2 = H g_phph is an invariant of the static axisymmetric metric.  The BGR part leaves it
unchanged, but the RN dQ mode changes the rod half-length G -> G' (G'^2 = M^2 - (Q+aQ)^2), so our
solution is evaluated by mapping (rho, z) -> (r, th) with RN(M, Q + eps aQ):
    H = f_{M,Q+eps aQ}(r) (1 - eps W(r,th)),  Phi = (Q + eps aQ)/r + eps P(r,th),
and compared with d/d eps of the swapped-role AB solution at the same (rho, z),
z measured from the big hole's rod centre (AB: big source at z = ell, small at z = 0).
"""
import mpmath as mp
from s1_ab_fields import ab_HPhi, m1_of
mp.mp.dps = 40

def rth_from_weyl(M, Qv, rho, zb):
    G = mp.sqrt(M**2 - Qv**2)
    x = (mp.sqrt(rho**2 + (zb + G)**2) + mp.sqrt(rho**2 + (zb - G)**2))/2
    return x + M, mp.acos(zb/x)

worst = 0
for (M, Q, b) in [(1, mp.mpf('0.6'), 7), (1, mp.mpf('0.3'), 4), (2, mp.mpf('0.5'), 5), (1, mp.mpf('0.95'), 3)]:
    q = mp.mpf(1); G2 = M**2 - Q**2
    f = lambda r, Qv=Q: 1 - 2*M/r + Qv**2/r**2
    fb = f(b); m = q*Q*b*mp.sqrt(fb)/(M*b - Q**2); aQ = q*G2/(M*b - Q**2); ell = b - M
    rp = M + mp.sqrt(G2)
    def W(r, th):
        N = (r - M)*(b - M) - G2*mp.cos(th)
        D = mp.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*mp.cos(th) - G2*mp.sin(th)**2)
        return 2*m/(b*r*mp.sqrt(fb))*N/D
    P = lambda r, th: (M*r - Q**2)/(2*r*Q)*W(r, th)
    def ours(e, rho, zb):
        Qe = Q + e*aQ
        r, th = rth_from_weyl(M, Qe, rho, zb)
        return f(r, Qe)*(1 - e*W(r, th)), Qe/r + e*P(r, th)
    print(f'M={M} Q={Q} b={b}  (r+={mp.nstr(rp, 6)})')
    for (dx, t) in [('0.7', '0.3'), ('0.7', '2.8'), ('3', '1.4'), ('9', '0.3'), ('25', '2.0'), ('0.05', '1.0')]:
        r0, th0 = rp + mp.mpf(dx), mp.mpf(t)
        rho = mp.sqrt((r0 - M)**2 - G2)*mp.sin(th0); zb = (r0 - M)*mp.cos(th0)
        zab = ell - zb
        ab = [mp.diff(lambda e: ab_HPhi(m1_of(e*q, M, Q, ell), e*q, M, Q, ell, rho, zab)[k], 0) for k in (0, 1)]
        ou = [mp.diff(lambda e: ours(e, rho, zb)[k], 0) for k in (0, 1)]
        rel = max(abs(ab[k] - ou[k])/abs(ab[k]) for k in (0, 1))
        worst = max(worst, rel)
        print(f'   r={mp.nstr(r0, 5):>7} th={t:>4}: dH AB {mp.nstr(ab[0], 16):>22} ours {mp.nstr(ou[0], 16):>22} | '
              f'dPhi AB {mp.nstr(ab[1], 16):>21} ours {mp.nstr(ou[1], 16):>21} | rel {mp.nstr(rel, 2)}')
print('worst relative difference:', mp.nstr(worst, 3))
