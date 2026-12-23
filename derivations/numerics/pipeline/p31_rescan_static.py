"""Re-run of the static C_own scan (Figs. 3-4) with the corrected mode-sum tail (p7_route_a.regularize:
the tail is now exactly minus the partial sum of the fitted terms; it was truncated at L + 200000 before).
Uses the parallel code (static_parallel.run_point, 4 processes); writes scan_Q<Q>.json in the same format."""
import json, time, numpy as np, warnings
warnings.filterwarnings('ignore')
from static_parallel import run_point
from p10_scan import cown, hole_charge_change

if __name__ == '__main__':
    grid = {'0.3': ['3', '4', '6', '9', '14'], '0.6': ['3', '4', '7', '10', '14'], '0.9': ['2.5', '4', '6', '9', '14']}
    for Qv, bvals in grid.items():
        out = {'Q': Qv, 'points': []}
        for bv in bvals:
            M, Q, b = 1.0, float(Qv), float(bv)
            res = run_point(1, Qv, bv, Lmax=30, nproc=4)
            q = (M*b - Q*Q)/(Q*b*np.sqrt(1 - 2*M/b + Q*Q/b**2))
            rec = dict(b=b, target=res['target'], CA=res['CA'], CB=res['CB'], aQ=-hole_charge_change(M, Q, b),
                       aQ_exact=q*(M*M - Q*Q)/(M*b - Q*Q), tA=res['wall'], tB=0.0)
            if Qv == '0.6' and bv == '7':
                f = lambda r: 1 - 2*M/r + Q*Q/r**2
                P = dict(M=M, Q=Q, b=b, f=f)
                for route in 'AB':
                    rows = [dict(l=r_['l'], **r_[route]) for r_ in res['rows']]
                    rec['rows' + route] = rows
                    rec['partial' + route] = [cown(rows, P, rec['aQ'], Lcut=L) for L in range(14, 31)]
            out['points'].append(rec)
            print(f'Q={Qv} b={bv}: relA={abs(res["CA"]/res["target"] - 1):.1e} relB={abs(res["CB"]/res["target"] - 1):.1e} '
                  f'({res["wall"]:.0f} s)', flush=True)
            json.dump(out, open(f'scan_Q{Qv}.json', 'w'), default=float)
    print('done', flush=True)
