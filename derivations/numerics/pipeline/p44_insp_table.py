"""Ch. 5: LaTeX table of eps*N and eps*t (to r_ISCO + 0.05M, from M Omega_0 = 20^{-3/2}) for equations B and C."""
import json
R = json.load(open('insp_results.json'))
by = {(r['Q'], r['qm'], r['model']): r for r in R}
rows = []
for Q in (0.3, 0.6, 0.9, 0.99):
    for qm in (-1.0, -0.5, 0.5, Q, 1.0):
        if (Q, qm, 'B') not in by or (Q, qm, 'C') not in by: continue
        b, c = by[(Q, qm, 'B')], by[(Q, qm, 'C')]
        lab = f'{qm:+g}'
        rows.append(f"{Q} & ${lab}$" + (r' ($=Q/M$)' if qm == Q else '') + f" & {b['r_in']:.2f} & {b['N_0.05']:.3f} & {c['N_0.05']:.3f} & {b['N_0.05']/c['N_0.05']:.2f} & "
                    f"{b['t_0.05']:.0f} & {c['t_0.05']:.0f} \\\\")
open('../latex/insp_table.tex', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows))
