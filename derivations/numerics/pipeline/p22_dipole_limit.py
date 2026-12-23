"""Large-r0 limit of the EM-flux ratio (equation C over equation B): expected (1 - (Q/M)/(q/m))^2 from the
total electric dipole (q - Q m/M) x_p of the two-body system (the hole recoils in C, not in B)."""
import sys, numpy as np
from multiprocessing import Pool
from p16_circ_sources import source_modes
from circ_modes import CircMode
def task(args):
    Q, r0, qm, l, m, model = args
    S, o = source_modes(1.0, Q, r0, qm, l, m)
    cm = CircMode(1.0, Q, r0, l, m, m*o['Om'], S, model=model)
    w = cm.w
    return model, 16*l*(l + 1)*w*w/(32*np.pi)*(abs(cm.Cplus[1])**2 + abs(cm.Cminus[1])**2)
if __name__ == '__main__':
    for (Q, qm) in [(0.6, 1.0), (0.3, 0.5), (0.9, -0.5), (0.3, -1.0)]:
        pred = (1 - Q/qm)**2
        row = []
        for r0 in [15.0, 50.0, 200.0, 1000.0]:
            jobs = [(Q, r0, qm, l, m, mod) for mod in 'BC' for l in range(1, 5) for m in range(1, l + 1)]
            with Pool(4) as p:
                res = p.map(task, jobs)
            EB = sum(x[1] for x in res if x[0] == 'B'); EC = sum(x[1] for x in res if x[0] == 'C')
            row.append(f'r0={r0:g}: {EC/EB:.5f}')
        print(f'Q={Q} q/m={qm:+}: predicted (1-(Q/M)/(q/m))^2 = {pred:.5f};  ' + ', '.join(row), flush=True)
