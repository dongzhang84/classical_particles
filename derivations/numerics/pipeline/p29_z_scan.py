"""Sec. 4.9.2: redshift-type invariant z^R for equations C and B on the 48 circular orbits of the flux comparison."""
import json, os, time, numpy as np
from p28_redshift_total import compute
from p16_circ_sources import orbit
if __name__ == '__main__':
    pts = json.load(open('flux_compare.json'))
    out_file = 'z_compare.json'
    done = json.load(open(out_file)) if os.path.exists(out_file) else []
    have = {(p['Q'], p['qm'], p['r0']) for p in done}
    for p in pts:
        key = (p['Q'], p['qm'], p['r0'])
        if key in have: continue
        t0 = time.time()
        rC = compute(1.0, p['Q'], p['r0'], p['qm'], 30, 'C')
        rB = compute(1.0, p['Q'], p['r0'], p['qm'], 30, 'B')
        ut = orbit(1.0, p['Q'], p['r0'], p['qm'])[0]
        rec = dict(Q=p['Q'], qm=p['qm'], r0=p['r0'], isco=p['isco'], ut=ut, zC=rC['zR'], zB=rB['zR'],
                   spreadC=rC['spread'], spreadB=rB['spread'], sideC=rC['side'], sideB=rB['side'])
        done.append(rec); json.dump(done, open(out_file, 'w'), indent=1)
        print(f'[{len(done)}/48] Q={p["Q"]} q/m={p["qm"]:+} r0={p["r0"]}: zC = {rC["zR"]:.10e} zB = {rB["zR"]:.10e} '
              f'(fit {rC["spread"]:.0e}/{rB["spread"]:.0e}, sides {rC["side"]:.0e}/{rB["side"]:.0e}) {time.time() - t0:.0f} s', flush=True)
    print('done', flush=True)
