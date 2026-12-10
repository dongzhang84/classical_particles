"""Export our own cross-term results (stage 4, round 2 = V4) for the comparison with the
blind recomputation.  Reads the pickles written by ck2nz.py (run it first):
ck2nz_lower.pkl (order-1 background response solb and order-2 solution sol1, free parameters
set to zero as in P gauge) and ck2nz_ii.pkl (order-3 bilinear equations, conditions,
solution, free set).  Writes blind3_ours.txt.  Naming as in ckpt15_l1.py (see
docs/charged_bh_motion/verification/blind/verif_blind2_report.md section 3)."""
import pickle, sympy as sp
out = []
low = pickle.load(open('ck2nz_lower.pkl', 'rb'))
for k in ('solb', 'sol1'):
    out.append(f'=== {k} (free parameters set to zero) ===')
    for s, v in sorted(low[k].items(), key=lambda kv: str(kv[0])):
        out.append(f'{s} = {sp.factor(v)}')
ii = pickle.load(open('ck2nz_ii.pkl', 'rb'))
out.append(f"=== order-3 bilinear equations: {len(ii['eqs'])} ===")
out += [str(e) for e in ii['eqs']]
out.append('=== conditions on the data (row reduction, data columns last) ===')
out += [str(sp.factor(c)) for c in ii['cond']]
out.append('=== free order-3 responses ===')
out.append(str(ii['free3']))
open('blind3_ours.txt', 'w').write('\n'.join(out) + '\n')
print('wrote blind3_ours.txt,', len(out), 'lines')
