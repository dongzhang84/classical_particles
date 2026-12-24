"""Sec. 4.6: redshift change du^t at fixed Omega for equations C and B on all 72 orbits
(flux_compare.json + flux_compare_extra.json).  Writes redshift_compare.json."""
import json, os, time
from p35_redshift_obs import observable
if __name__ == '__main__':
    pts = json.load(open('flux_compare.json')) + json.load(open('flux_compare_extra.json'))
    fn = 'redshift_compare.json'
    done = json.load(open(fn)) if os.path.exists(fn) else []
    have = {(p['Q'], p['qm'], p['r0']) for p in done}
    for k, p in enumerate(pts):
        key = (p['Q'], p['qm'], p['r0'])
        if key in have: continue
        t0 = time.time()
        oC = observable(1.0, p['Q'], p['r0'], p['qm'], 'C'); oB = observable(1.0, p['Q'], p['r0'], p['qm'], 'B')
        done.append(dict(Q=p['Q'], qm=p['qm'], r0=p['r0'], isco=p['isco'], dutC=oC['dut'], dutB=oB['dut'],
                         FrC=oC['Fr'], FrB=oB['Fr'], halfhuuC=oC['half_huu'], CdiagC=oC['Cdiag'], FspreadC=oC['Fspread'],
                         drC=oC['dr'], drB=oB['dr']))
        json.dump(done, open(fn, 'w'), indent=1)
        print(f"[{len(done)}/{len(pts)}] Q={p['Q']} q/m={p['qm']:+.3f} r0={p['r0']:.3f}: du^t C={oC['dut']:.6e} B={oB['dut']:.6e} "
              f"(F^r C={oC['Fr']:.4e} B={oB['Fr']:.4e}, C-diag {oC['Cdiag']:.0e}) {time.time() - t0:.0f} s", flush=True)
    print('done', flush=True)
