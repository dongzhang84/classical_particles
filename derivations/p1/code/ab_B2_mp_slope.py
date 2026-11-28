"""Slope of the invariant B2 at the Majumdar-Papapetrou point: B2/(e2 - m2) as e2 -> m2+
for several separations R (m2 = 1, e = 1). Supports 'B2 vanishes linearly at MP' (paper Sec. 6.4)."""
import mpmath as mp
from ab_numeric import coeffs as Bcoeffs
mp.mp.dps = 60
for R in [mp.mpf(11), mp.mpf(21), mp.mpf(41), mp.mpf(81)]:
    row = []
    for q in ['1.001', '1.0001', '1.00001']:
        Q = mp.mpf(q)
        B = Bcoeffs(mp.mpf(1), mp.mpf(1), Q, R - 1, n=3)
        row.append((q, mp.nstr(B[2]/(Q - 1), 8), mp.nstr(B[1]/(Q**2 - 1), 8)))
    print(f'R={mp.nstr(R,3)}', row, flush=True)
