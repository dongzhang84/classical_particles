"""C_own from the mode sum (routes A and B) over a grid of (Q, b), for Figs. 3 and 4.
Usage: python p10_scan.py Q  -> writes scan_Q<Q>.json (C_own per b and route, plus per-mode rows)."""
import sys, json, time, numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.integrate import quad
import p7_route_a as A
import p9_route_b as B
from p7_route_a import regularize

def cown(rows, P, aQ, Lcut=None):
    rows = [r_ for r_ in rows if Lcut is None or r_['l'] <= Lcut]
    ls = [r_['l'] for r_ in rows]
    SN = regularize([r_['N'] for r_ in rows], ls)[0]
    SdN = regularize([r_['dN'] for r_ in rows], ls)[0]
    SdP = regularize([r_['dP'] for r_ in rows], ls)[0]
    M, Q, b, f = P['M'], P['Q'], P['b'], P['f']
    N0b = np.sqrt(f(b))
    dsq = lambda r: (Q/r**2)/np.sqrt(f(r))
    d2 = lambda r: (-2*Q/r**3)/np.sqrt(f(r)) - (Q/r**2)*(2*M/r**2 - 2*Q*Q/r**3)/(2*f(r)**1.5)
    dN = SN + aQ*dsq(b); dNp = SdN + aQ*d2(b); dPp = SdP - aQ/b**2
    N0p = (2*M/b**2 - 2*Q*Q/b**3)/(2*N0b); P0p = -Q/b**2
    lnr = lambda r: np.log(abs(((2*M/r**2 - 2*Q*Q/r**3)/(2*np.sqrt(f(r))))/(-Q/r**2)))
    hh = 1e-5; dln = (lnr(b + hh) - lnr(b - hh))/(2*hh)
    return dNp/N0p - dPp/P0p - dln*dN/N0p

def hole_charge_change(M, Q, b, m=1.0):
    """Gauss flux of the l = 0 mode of the closed-form field between hole and particle."""
    G2 = M*M - Q*Q; fb = 1 - 2*M/b + Q*Q/b**2; N0b = np.sqrt(fb)
    def W0(r):
        return 0.5*quad(lambda x: 2*m/(b*r*N0b)*((r - M)*(b - M) - G2*x)
                        /np.sqrt((r - M)**2 + (b - M)**2 - 2*(r - M)*(b - M)*x - G2*(1 - x*x)), -1, 1, epsrel=1e-13)[0]
    P0 = lambda r: (M*r - Q*Q)/(2*r*Q)*W0(r)
    r0 = (M + np.sqrt(G2) + b)/2; h = 1e-4
    dP0 = (-P0(r0 + 2*h) + 8*P0(r0 + h) - 8*P0(r0 - h) + P0(r0 - 2*h))/(12*h)
    return Q*W0(r0) - r0**2*dP0

if __name__ == '__main__':
    Qv = sys.argv[1]
    bvals = {'0.3': ['3', '4', '6', '9', '14'], '0.6': ['3', '4', '7', '10', '14'], '0.9': ['2.5', '4', '6', '9', '14']}[Qv]
    Lmax = 30
    out = {'Q': Qv, 'points': []}
    for bv in bvals:
        M, Q, b = 1.0, float(Qv), float(bv)
        q = (M*b - Q*Q)/(Q*b*np.sqrt(1 - 2*M/b + Q*Q/b**2))
        target = -M**2*b**2*q*(M*M - Q*Q)/(Q*(M*b - Q*Q)**3)
        aQ = -hole_charge_change(M, Q, b)
        t0 = time.time()
        rowsA, PA = A.run(1, Qv, bv, Lmax=Lmax)
        CA = cown(rowsA, PA, aQ)
        t1 = time.time()
        rowsB, PB = B.run(1, Qv, bv, Lmax=Lmax)
        CB = cown(rowsB, PB, aQ)
        t2 = time.time()
        rec = dict(b=b, target=target, CA=CA, CB=CB, aQ=aQ, aQ_exact=q*(M*M - Q*Q)/(M*b - Q*Q), tA=t1 - t0, tB=t2 - t1)
        if (Qv == '0.6' and bv == '7'):
            rec['rowsA'] = rowsA; rec['rowsB'] = rowsB
            rec['partialA'] = [cown(rowsA, PA, aQ, Lcut=L) for L in range(14, Lmax + 1)]
            rec['partialB'] = [cown(rowsB, PB, aQ, Lcut=L) for L in range(14, Lmax + 1)]
        out['points'].append(rec)
        print(f'Q={Qv} b={bv}: C_A={CA:.10e} C_B={CB:.10e} target={target:.10e} relA={abs(CA/target-1):.1e} '
              f'relB={abs(CB/target-1):.1e}  ({t1-t0:.0f}s, {t2-t1:.0f}s)', flush=True)
        json.dump(out, open(f'scan_Q{Qv}.json', 'w'), default=float)
    print('done', flush=True)
