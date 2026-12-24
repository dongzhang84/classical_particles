"""Sec. 6: ISCO-shift scan, equations B then C.  Q/M in {0.3, 0.6, 0.9}, q/m in {-0.5, +0.5, Q/M};
radii r_c + {0.05, 0.1, 0.2, 0.4, 0.8} (r_c = test ISCO).  Each point appended to isco_points.json by p48."""
import json, os, subprocess, sys, time
from scipy.optimize import brentq
from p45_isco_formula import coeffs
sets = [(Q, qm) for Q in (0.3, 0.6, 0.9) for qm in (-0.5, 0.5, Q)]
models = sys.argv[1:] or ['B', 'C']
for model in models:
    for Q, qm in sets:
        rc = brentq(lambda x: coeffs(1.0, Q, qm, x)['wr2'], 3.0, 8.0)
        for dr in (0.05, 0.1, 0.2, 0.4, 0.8):
            r0 = round(rc + dr, 6)
            done = os.path.exists('isco_points.json') and any(
                abs(d['r0'] - r0) < 1e-9 and d['Q'] == Q and d['qm'] == qm and d['model'] == model
                for d in json.load(open('isco_points.json')))
            if done: continue
            subprocess.run([sys.executable, 'p48_isco_point.py', '1', str(Q), str(r0), str(qm), model, '30'])
print('SCAN DONE', flush=True)
