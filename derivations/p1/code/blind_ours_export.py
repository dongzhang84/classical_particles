"""Export our own results (stage 2 of docs/charged_bh_motion/verification/verif_plan.md) in the JSON format of
docs/charged_bh_motion/verification/blind/verif_blind_spec.md, for the comparison with the blind recomputation.

B1: the matrix as written by level2.py (level2_matrix.txt; rerun level2.py to refresh).
B2: printed by level4_l1.py.  B3: printed by level4_Q.py (x components, R^-2 rows;
the t/r^3 rows of a static product vanish).  w1 = -2/3 (B) + 2/3 (D) + (E), normalized
so that the R^E weight is 1.  Output: blind_ours.json."""
import json, re, subprocess, sys
import sympy as sp

rows = ['A', 'B', 'C', 'D', 'E', 'F', 'X', 'Y', 'Z']
cols = {'DA': 'D^A', 'DC': 'D^C', 'DE': 'D^E', 'DF': 'D^F', 'E0': 'E^0', 'EC': 'E^C',
        'HA': 'H^A', 'HD': 'H^D', 'HE': 'H^E', 'HF': 'H^F', 'KB': 'dotK^B', 'KC': 'dotK^C',
        'HP': "H'", 'KBp': "dotK'^B", 'KCp': "dotK'^C"}
lines = open('level2_matrix.txt').read().strip().splitlines()
names = eval(lines[0])
M, q = sp.symbols('M q')
B1 = {}
for ln in lines[1:]:
    r, vals = ln.split(' ', 1)
    vals = sp.sympify(vals.replace('[', '(').replace(']', ')'))
    for n, v in zip(names, vals):
        B1[f'R^{r},{cols[n]}'] = str(sp.nsimplify(v))

py = sys.executable
out_l1 = subprocess.run([py, 'level4_l1.py'], capture_output=True, text=True).stdout
B2 = {k: v for k, v in re.findall(r'^(\w+) (\[.*\])$', out_l1, re.M)}
B2['a'] = re.search(r'^a = (\[.*\])$', out_l1, re.M).group(1)

out_q = subprocess.run([py, 'level4_Q.py', 'EBG'], capture_output=True, text=True).stdout
blk = out_q.split('--- (eps mu1 mu2), R^-2 ---')[1].split('---')[0]
B3 = {}
for k, v in re.findall(r'^\s+(\w+): (\[.*\])$', blk, re.M):
    B3[f'Q^{k}_x'] = str(sp.sympify(v)[0]) if k in 'ADEFX' else v
w1 = {'R^B': '-2/3', 'R^D': '2/3', 'R^E': '1'}
B3['w1'] = w1
Qx = {k[2]: sp.sympify(v) for k, v in B3.items() if k.startswith('Q^') and len(k) == 5}
B3['w1Q_x'] = str(sp.factor(sum(sp.Rational(w) * Qx.get(r[2], 0) for r, w in w1.items())))
json.dump({'tool': 'SymPy (our programs)', 'B1': B1, 'B2': B2, 'B3': B3},
          open('blind_ours.json', 'w'), indent=1, ensure_ascii=False)
print(len(B1), 'matrix entries;', 'w1Q_x =', B3['w1Q_x'])
