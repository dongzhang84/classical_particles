"""Energy balance for equation C on circular orbits: -F_t^self/u^t from the radiative field at the particle
(sum over (l, m>0) of 2 Re) must equal the total flux Edot_inf + Edot_H.  Mode-by-mode comparison."""
import sys, numpy as np
from multiprocessing import Pool
from p16_circ_sources import source_modes
from circ_modes import CircMode
from circ_fields import even_fields, odd_fields, Ft_mode

def task(args):
    M, Q, r0, qm, l, m = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']
    ret = CircMode(M, Q, r0, l, m, w, S); adv = CircMode(M, Q, r0, l, m, w, S, adv=True)
    y = (ret.y_out - adv.y_out)/2                       # radiative field (h, h', a, a') at r0
    parity = ret.parity
    fields = even_fields(M, Q, l, w) if parity == 'even' else odd_fields(M, Q, l, w)
    Ft = Ft_mode(M, Q, r0, qm, 1.0, l, m, w, y, o['Y'], o['Yth'], parity, fields, o['ut'], o['uph'])
    Pl = 2*np.real(Ft)/o["ut"]          # power lost: -dE/dt = +F_t/u^t (E = -p_t, dE/dtau = -F_t)
    Ei, Eh = ret.flux()
    return l, m, Pl, Ei + Eh

if __name__ == '__main__':
    cases = [(1.0, 0.0, 10.0, 0.0), (1.0, 0.3, 10.0, 0.1), (1.0, 0.6, 8.0, 0.5), (1.0, 0.9, 8.0, -0.5)]
    lmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    for (M, Q, r0, qm) in cases:
        lmin = 2 if (Q == 0 and qm == 0) else 1
        jobs = [(M, Q, r0, qm, l, m) for l in range(lmin, lmax + 1) for m in range(1, l + 1)]
        with Pool(4) as p:
            res = p.map(task, jobs)
        Pl = sum(x[2] for x in res); Ef = sum(x[3] for x in res)
        worst = max(abs(x[2]/x[3] - 1) for x in res if abs(x[3]) > 1e-12*abs(Ef))   # modes that matter
        print(f'Q={Q} r0={r0} q/m={qm}: F_t/u^t = {Pl:.12e}, flux = {Ef:.12e}, rel diff {abs(Pl/Ef - 1):.1e}, worst single mode {worst:.1e}', flush=True)
        if worst > 1e-6:
            for x in res[:6]:
                print(f'    (l,m)=({x[0]},{x[1]}): local {x[2]:.6e} flux {x[3]:.6e} ratio {x[2]/x[3]:.6f}')
