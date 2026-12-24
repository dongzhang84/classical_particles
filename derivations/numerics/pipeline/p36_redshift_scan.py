"""Sec. 4.6: redshift change du^t at fixed Omega for equations C and B on all 72 orbits
(flux_compare.json + flux_compare_extra.json).  One persistent pool (symbolic caches survive across orbits);
for equation C each (l, m) is solved once and gives both its F^r and its 1/2 h_uu.  Writes redshift_compare.json."""
import json, os, time, numpy as np
from multiprocessing import Pool
from scipy.special import sph_harm_y
from p16_circ_sources import source_modes, orbit
from circ_modes import CircMode
from circ_force import Fr_from_components, dut_from
from p34_Fr_C import fd, low_l0, low_l1odd, cfac
from p26_redshift import fields_for, z_side
from p27_low_modes import l0_mode, l1odd_mode
import p28_redshift_total as P

def task(args):
    M, Q, r0, qm, l, m, model = args
    S, o = source_modes(M, Q, r0, qm, l, m)
    w = m*o['Om']
    cm = CircMode(M, Q, r0, l, m, w, S, model=model)
    fl = fd(M, Q, l, cm.parity, model)
    fz = fields_for(M, Q, l, cm.parity) if model == 'C' else None
    out = {}
    for side, y in (('+', cm.y_out), ('-', cm.y_in)):
        comp = {k: complex(fn(r0, w, *y)) for k, fn in fl.items()}
        Fr = Fr_from_components(M, Q, r0, qm, 1.0, m, w, comp, cm.parity, o['ut'], o['uph'])
        hh = z_side(M, Q, r0, qm, w, y, o['Y'], o['Yth'], cm.parity, fz, o['ut'], o['Om'], 'C', True) if model == 'C' else 0.0
        out[side] = (Fr, hh)
    return l, m, cm.parity, out

def observable(pool, M, Q, r0, qm, model, jmax=30):
    jobs = [(M, Q, r0, qm, l, m, model) for l in range(1, jmax + 2) for m in range(0, l + 1) if not (l == 1 and m == 0)]
    res = pool.map(task, jobs, chunksize=1)
    f0Y, f1D, hl = {}, {}, {}
    for l, m, par, out in res:
        for s in '+-':
            (f0Y if par == 'even' else f1D)[(l, m, s)] = out[s][0]
            if l <= jmax and model == 'C':
                hl.setdefault(l, {'+': 0.0, '-': 0.0})[s] += (1.0 if m == 0 else 2.0)*np.real(out[s][1])
    o1 = low_l1odd(M, Q, r0, qm, model)
    for s in '+-':
        f1D[(1, 0, s)] = o1[s]
    l0 = low_l0(M, Q, r0, qm, model)
    Fj = {}
    for j in range(0, jmax + 1):
        Fj[j] = {}
        for s in '+-':
            tot = 0.0
            for m in range(0, j + 1):
                Yjm = complex(sph_harm_y(j, m, np.pi/2, 0.0))
                term = f0Y.get((j, m, s), 0.0) + (j - 1)*cfac(j, m)*f1D.get((j - 1, m, s), 0.0) \
                       - (j + 2)*cfac(j + 1, m)*f1D.get((j + 1, m, s), 0.0)
                tot += (1.0 if m == 0 else 2.0)*np.real(Yjm*term)
            Fj[j][s] = tot + (np.real(l0[s]) if j == 0 else 0.0)
    Fbar = {j: 0.5*(v['+'] + v['-']) for j, v in Fj.items()}
    Fr, B, _ = P.regularize(Fbar, jmax, jmax - 14, 3)
    ls = np.arange(jmax - 14, jmax + 1)
    A = np.array([[1.0, 1/(l + 0.5)] + [P.basis(l, k) for k in (1, 2, 3)] for l in ls])
    Cdiag = np.linalg.lstsq(A, np.array([Fbar[l] for l in ls]), rcond=None)[0][1]
    hh = 0.0
    if model == 'C':
        ut, uph, Om, f0 = orbit(M, Q, r0, qm)
        zl = {l: 0.5*(v['+'] + v['-']) for l, v in hl.items()}
        zl[0] = 0.5*ut*ut*l0_mode(M, Q, r0, qm)['Htt']/np.sqrt(4*np.pi)
        ol = l1odd_mode(M, Q, r0, qm)
        zl[1] = zl.get(1, 0.0) + 0.5*ut*ut*2*Om*0.5*(ol['y_out'][0] + ol['y_in'][0])*(-np.sqrt(3/(4*np.pi)))
        hh = P.regularize(zl, jmax, jmax - 14, 3)[0]
    dut, dr = dut_from(M, Q, r0, qm, Fr, 2*hh)
    return dict(Fr=Fr, Cdiag=Cdiag, half_huu=hh, dut=dut, dr=dr)

if __name__ == '__main__':
    pts = json.load(open('flux_compare.json')) + json.load(open('flux_compare_extra.json'))
    fn = 'redshift_compare.json'
    done = json.load(open(fn)) if os.path.exists(fn) else []
    have = {(p['Q'], p['qm'], p['r0']) for p in done}
    with Pool(4) as pool:
        for p in pts:
            key = (p['Q'], p['qm'], p['r0'])
            if key in have: continue
            t0 = time.time()
            oC = observable(pool, 1.0, p['Q'], p['r0'], p['qm'], 'C'); oB = observable(pool, 1.0, p['Q'], p['r0'], p['qm'], 'B')
            done.append(dict(Q=p['Q'], qm=p['qm'], r0=p['r0'], isco=p['isco'], dutC=oC['dut'], dutB=oB['dut'],
                             FrC=oC['Fr'], FrB=oB['Fr'], halfhuuC=oC['half_huu'], CdiagC=oC['Cdiag'], drC=oC['dr'], drB=oB['dr']))
            json.dump(done, open(fn, 'w'), indent=1)
            print(f"[{len(done)}/{len(pts)}] Q={p['Q']} q/m={p['qm']:+.3f} r0={p['r0']:.3f}: du^t C={oC['dut']:.6e} B={oB['dut']:.6e} "
                  f"(F^r C={oC['Fr']:.4e} B={oB['Fr']:.4e}, C-diag {oC['Cdiag']:.0e}) {time.time() - t0:.0f} s", flush=True)
    print('done', flush=True)
