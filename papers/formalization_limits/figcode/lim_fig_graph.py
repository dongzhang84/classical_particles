"""Fig. 2 of lean_formalization_limits_en: the 42 upstream nodes of the first-order equation of motion,
coloured by evidence status. Reads lim_nodes.json (exported from the dependency graph), writes
../figures/lim_eom1_graph.pdf via graphviz (dot + tred)."""
import json, subprocess, os, sys
from lim_legend import legend
OUT = sys.argv[1] if len(sys.argv) > 1 else '../figures/lim_eom1_graph.pdf'
N = json.load(open('lim_nodes.json')); B = {x['id']: x for x in N}
def up(n, a):
    if n in a: return
    a.add(n); [up(d, a) for d in B[n]['deps']]
S = set(); up('eom1', S)
lab = {'A_GW': 'limit assumptions (i)-(iii)', 'A_fam': 'solution family,\nmatched expansions', 'A_H': 'near zone is RN (H)',
 'L_micro': 'propagation of\nsingularities', 'L_ZPhad': 'Hadamard form of\nsingular field (ZP)', 'L_Fermi': 'Fermi-coordinate\nexpansion',
 'conv': 'field equations,\nconventions', 'scaled': 'near-zone fields\n(definition)', 'scalealg': 'scaling algebra', 'scaling': 'scaling maps\nsolutions to solutions',
 'conseq': 'direct consequences', 'ordalg': 'order reindexing', 'ordmatch': 'far/near order\nmatching', 'RNalg': 'RN isotropic\nexpansion (algebra)',
 'RN': 'RN background\nexpansion', 'nearexp': 'near-zone expansion\n(definition)', 'hieralg': 'order-by-order\ncoefficients', 'hier': 'near-zone hierarchy',
 'classify': 'data vs unknowns;\nnecessity', 'harmalg': 'completeness of\nl=1 structures', 'sector': 'reduction to\nl=1 sector', 'mat_Dg': 'matrix: metric data',
 'mat_De': 'matrix: EM data', 'mat_U': 'matrix: unknowns', 'mat_Mx': 'matrix: Maxwell rows', 'null': 'left null space', 'master': 'master relation',
 'lor0': 'zeroth order Ma=qE', 'dimpar': 'no near-zone\nlocal term', 'Qid': 'diffeomorphism\nidentity', 'gaugedef': 'gauge transformations\n(definition)',
 'far1': 'retarded + smooth\n(Lemma B)', 'Sr0': 'singular field,\nr^0 terms', 'testbody': 'linearized\ntest-body equation', 'near1': 'first-order\nnear-zone solution',
 'cconst': 'constant metric\nof near field', 'dataalg': 'reading off\nfar-zone data', 'data2': 'only regular field\nin the data', 'mono': 'monopole correction',
 'w1s': 'source w1 s', 'eom1alg': 'substitution\nidentity', 'eom1': 'FIRST-ORDER\nEQUATION OF MOTION'}
assert set(lab) == S, S ^ set(lab)
col = {'O': ('#e1d5e7', '#9673a6'), 'F': ('#f4cccc', '#a61c00'), 'G': ('#e6e6e6', '#666666'), 'E': ('#fff2cc', '#bf9000'),
       'B': ('#cfe2f3', '#1155cc'), 'V': ('#d9ead3', '#38761d')}
L = ['digraph G {', 'rankdir=TB; nodesep=0.06; ranksep=0.22; ratio=compress; size="6.2,9.6"; splines=true;',
     'node [shape=box, style="rounded,filled", fontname="Helvetica", fontsize=16, margin="0.07,0.03", penwidth=1.2];',
     'edge [color="#8c8c8c", arrowsize=0.5, penwidth=0.8];']
order = [x['id'] for x in N if x['id'] in S]
for i in order:
    f, c = col[B[i]['status']]
    extra = ', penwidth=2.6, fontsize=17' if i == 'eom1' else ''
    L.append(f'"{i}" [label="{lab[i]}", fillcolor="{f}", color="{c}"{extra}];')
for i in order:
    for d in B[i]['deps']:
        if d in S: L.append(f'"{d}" -> "{i}";')
L.append(legend(16, main=True, per_row=4))
L.append('}')
src = '\n'.join(L)
red = subprocess.run(['tred'], input=src, capture_output=True, text=True).stdout
os.makedirs('../figures', exist_ok=True)
subprocess.run(['dot', '-Tpdf', '-o', OUT], input=red, text=True, check=True)
print('nodes', len(S))
